"""Offline API 35 CI only. Preinstall 1104101 and use one temporary signer.
Run after scripts/ci-offline-emulator.sh and adb root. Only read app data.
UI and progress checks follow android-release114.py for the notebook entry.
"""
import json
from pathlib import Path
import re
import subprocess
import sys
import time
import xml.etree.ElementTree as ET

PKG = 'com.seedsbits.game'
BOOK = 'book-v1-1'
PAIRS = [(8, 17), (4, 5), (9, 11), (7, 14)]
INITIAL = {4: 9, 5: 1, 7: 1, 8: 6, 9: 3, 11: 3, 14: 9, 17: 4}
OUT = Path('test-results/release115')
OUT.mkdir(parents=True, exist_ok=True)


def adb(*args):
    return subprocess.check_output(['adb', *args], timeout=75, text=True).strip()


def version(name, code):
    info = adb('shell', 'dumpsys', 'package', PKG)
    assert re.search(r'\bversionCode=' + str(code) + r'\b', info), code
    assert 'versionName=' + name in info.split(), name


def launch():
    adb('shell', 'am', 'start', '-W', '-n', PKG + '/.MainActivity')


def stop():
    adb('shell', 'am', 'force-stop', PKG)


def shot(name):
    (OUT / (name + '.png')).write_bytes(
        subprocess.check_output(['adb', 'exec-out', 'screencap', '-p'], timeout=20))


def wait(check, label):
    end = time.monotonic() + 50
    error = None
    while time.monotonic() < end:
        try:
            result = check()
            if result is not None and result is not False:
                return result
        except (subprocess.SubprocessError, KeyError, ET.ParseError, ValueError) as e:
            error = e
        time.sleep(.4)
    raise AssertionError(f'Timeout waiting for {label}') from error


def profile():
    root = ET.fromstring(adb('shell', 'cat', f'/data/user/0/{PKG}/shared_prefs/CapacitorStorage.xml'))
    values = {n.get('name'): n.text for n in root if n.tag == 'string'}
    return json.loads(values['seeds-bits.progress.v2']), json.loads(values['seeds-bits.settings.v1'])


def ui():
    path = '/sdcard/release115.xml'
    adb('shell', 'rm', '-f', path)
    adb('shell', 'uiautomator', 'dump', path)
    raw = adb('shell', 'cat', path)
    (OUT / 'last-ui.xml').write_text(raw)
    return [(n.get('content-desc') or n.get('text', ''), n) for n in ET.fromstring(raw).iter('node')]


def tap(node):
    l, t, r, b = map(int, re.findall(r'-?\d+', node.get('bounds')))
    assert 0 <= l < r and 0 <= t < b, node.attrib
    adb('shell', 'input', 'tap', str((l+r)//2), str((t+b)//2))


def expected(moves):
    removed = {i for pair in PAIRS[:moves] for i in pair}
    return {i: v for i, v in INITIAL.items() if i not in removed}


def board(moves):
    def scan():
        nodes, digits = {}, {}
        for label, node in ui():
            match = re.fullmatch(r'([1-9]), (?:строка|row) (\d+), (?:столбец|column) (\d+)', label)
            if match:
                v, row, col = map(int, match.groups())
                i = (row - 1) * 9 + col - 1
                digits[i], nodes[i] = v, node
        return nodes if digits == expected(moves) else None
    return wait(scan, f'visible board after {moves} moves')


def move(nodes, index):
    for i in PAIRS[index]:
        tap(nodes[i])
    time.sleep(.8)


def saved(moves):
    p, s = profile()
    session = p['sessions'][BOOK]
    state = session['current']
    digits = {i: v for i, v in enumerate(state['board']) if v}
    if moves == 4:
        return BOOK in p['done'] and not digits
    if (p['active'] == BOOK and state['moves'] == moves and digits == expected(moves)
            and len(session['packedHistory']) == moves):
        return (session['packedHistory'], p.get('hints'), p['meta'].get('wallet'),
                {k: s.get(k) for k in ('theme', 'sound', 'vibration', 'tutorialDone')})


def run(candidate, code, checks):
    assert adb('get-serialno').startswith('emulator-'), 'CI emulator only'
    assert adb('shell', 'id', '-u') == '0', 'adb root is needed to read saved progress'
    guard = json.loads(Path('test-results/offline-guard/guard.json').read_text())
    assert guard['emulatorProcessGroupVerified'] and guard['outboundProbeRejected']
    version('1.1.4', 1104101)
    launch()
    move(board(0), 0)
    board(1)
    wait(lambda: saved(1), 'first move saved in 1.1.4')
    shot('before-update')
    stop()
    before = saved(1)
    assert before
    checks['baselineMovePersisted'] = True

    adb('install', '-r', candidate)
    version('1.1.5', code)
    launch()
    labels = {'Resume puzzle 1', 'Продолжить задачу 1', 'Resume game', 'Продолжить игру'}
    resume = wait(lambda: next((n for text, n in ui() if text in labels and
                                n.get('clickable') == 'true'), None), 'resume control')
    shot('upgrade-menu')
    tap(resume)
    nodes = board(1)
    assert saved(1) == before, 'notebook history, hints, wallet or settings changed'
    shot('upgrade-resumed')
    checks['savedBoardResumedAndHistoryRetained'] = True
    move(nodes, 1)
    board(2)
    wait(lambda: saved(2), 'second move saved after upgrade')
    stop()
    assert saved(2)
    checks['newMovePersistedAfterUpgrade'] = True

    adb('uninstall', PKG)
    adb('install', candidate)
    version('1.1.5', code)
    launch()
    for i in range(len(PAIRS)):
        nodes = board(i)
        if i == 0:
            shot('fresh-first-task')
            checks['freshNotebookEntry'] = True
        move(nodes, i)
    wait(lambda: saved(4), 'first puzzle completed')
    shot('fresh-first-win')
    checks['freshFirstWin'] = True
    stop()
    launch()
    wait(lambda: any(n.get('class') == 'android.webkit.WebView' for _, n in ui()), 'restarted WebView')
    time.sleep(2)
    shot('fresh-restart')
    stop()
    assert saved(4)
    checks['winPersistedAfterRestart'] = True


if __name__ == '__main__':
    code = int(sys.argv[2]) if len(sys.argv) > 2 else 1105101
    report = dict(package=PKG, baseline=1104101, candidate=code, checks={}, passed=False,
                  scope='Offline API 35 emulator, same temporary CI signer on both APKs')
    try:
        run(sys.argv[1], code, report['checks'])
        report['passed'] = True
    finally:
        (OUT / 'acceptance.json').write_text(json.dumps(report, indent=2) + '\n')
        print(json.dumps(report))
