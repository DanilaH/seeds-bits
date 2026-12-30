"""Actual optimized store APK. CI-only signer, offline emulator, no live traffic.
The old-version scenario is prepared via actual UI by android-upgrade.py before.
This oracle checks durable state rather than requiring the old Home layout.
"""
import json, pathlib, re, subprocess, sys, time, xml.etree.ElementTree as ET

pkg = 'com.seedsbits.game'
out = pathlib.Path('test-results/release114')
out.mkdir(parents=True, exist_ok=True)
candidate, baseline = sys.argv[1:3]
checks = {}
progress_key = 'seeds-bits.progress.v2'
settings_key = 'seeds-bits.settings.v1'
def adb(*args):
    return subprocess.run(['adb', *args], check=True, capture_output=True, text=True, timeout=60).stdout
def stop():
    adb('shell','am','force-stop',pkg)
def launch():
    adb('shell','am','start','-W','-n',pkg+'/.MainActivity')
def prefs():
    x = ET.fromstring(adb('shell','cat',f'/data/user/0/{pkg}/shared_prefs/CapacitorStorage.xml'))
    v = {n.attrib['name']:n.text for n in x if n.tag == 'string'}
    return json.loads(v[progress_key]),json.loads(v[settings_key])
def until(fn, label, seconds=35):
    end = time.monotonic()+seconds
    last = None
    while time.monotonic()<end:
        try:
            last = fn()
            if last: return last
        except (subprocess.SubprocessError, KeyError, ET.ParseError, ValueError) as err:
            last = str(err)
        time.sleep(.4)
    raise AssertionError(f'{label}: {last!r}')
def tree():
    adb('shell','uiautomator','dump','/sdcard/release114.xml')
    s=adb('shell','cat','/sdcard/release114.xml')
    (out/'last-ui.xml').write_text(s)
    return ET.fromstring(s)
def label(n):
    return n.get('content-desc') or n.get('text','')
def tap(n):
    l,t,r,b=map(int,re.findall(r'\d+',n.get('bounds','')))
    assert l<r and t<b, n.attrib
    adb('shell','input','tap',str((l+r)//2),str((t+b)//2))
def cells():
    result={}
    for n in tree().iter('node'):
        m=re.fullmatch(r'([1-9]), (?:строка|row) (\d+), (?:столбец|column) (\d+)',label(n))
        if m:
            value,row,col=map(int,m.groups())
            result[(row-1)*9+col-1]=(value,n)
    return result
def shot(name):
    with (out/(name+'.png')).open('wb') as f:
        subprocess.run(['adb','exec-out','screencap','-p'],stdout=f,check=True)
def compare_sessions(before,after):
    assert before['active']==after['active']
    for id,old in before['sessions'].items():
        new=after['sessions'][id]
        for k in ('board','moves','additions'):
            assert old['current'].get(k)==new['current'].get(k),(id,k)
        assert old.get('packedHistory',[])==new.get('packedHistory',[]),id
    for id,n in before.get('hints',{}).items():
        assert after['hints'][id]==n, id
    for k in ('wallet','help'):
        if k in before.get('meta',{}):
            if k=='help':
                old=before['meta'][k]
                for part in ('inventory','install'):
                    if part in old:
                        assert old[part]==after['meta'][k][part],part
            else:
                assert before['meta'][k]==after['meta'][k],k
try:
    before,settings=prefs()
    assert before['active']=='classic'
    assert before['sessions']['classic']['current']['moves']>0
    assert len(before['sessions']['classic'].get('packedHistory',[]))>0
    adb('install','-r',candidate)
    launch()
    until(lambda: any(n.get('class')=='android.webkit.WebView' for n in tree().iter('node')),'WebView after update')
    # Wait for UI boot/save settlement, then verify persisted migrated profile.
    time.sleep(2)
    stop()
    after,new_settings=prefs()
    compare_sessions(before,after)
    for k in ('theme','sound','vibration','tutorialDone'):
        if k in settings: assert new_settings.get(k)==settings[k],k
    checks['upgradePreservesClassicNotebookUndoHintWalletAndSettings']=True
    launch()
    def ready_board():
        found=cells()
        if found:return found
        for n in tree().iter('node'):
            if label(n) in ('Resume Classic','Продолжить классику','Resume game','Продолжить игру') and n.get('clickable')=='true':
                tap(n)
                return None
    found=until(ready_board,'Resume previous game')
    assert len(found)==sum(bool(x) for x in before['sessions']['classic']['current']['board'])
    shot('upgrade-resume')
    checks['actualResumeAfterUpgrade']=True
    adb('uninstall',pkg)
    adb('install',candidate)
    launch()
    initial=[0,0,0,0,9,1,0,1,6,3,0,3,0,0,9,0,0,4]
    def first_board():
        f=cells()
        return f if {i:v for i,(v,n) in f.items()}=={i:v for i,v in enumerate(initial) if v} else None
    found=until(first_board,'Real first notebook entry')
    shot('fresh-first-task')
    checks['realFirstTask']=True
    for a,b in [(8,17),(4,5),(9,11),(7,14)]:
        # No injected JS or state; native touches in the optimized APK.
        found=until(lambda: (f if a in (f:=cells()) and b in f else None),'Legal first-task pair')
        tap(found[a][1]); tap(found[b][1])
        time.sleep(.8)
        if (a,b)!=(7,14):
            until(lambda: len(cells())==len(found)-2,'Pair removed')
    def won():
        p,s=prefs()
        session=p['sessions']['book-v1-1']
        return p if 'book-v1-1' in p['done'] and not any(session['current']['board']) else None
    p=until(won,'First win durable')
    shot('fresh-first-win')
    checks['firstWinDurable']=True
    stop(); launch()
    time.sleep(2)
    stop()
    p2,s=prefs()
    assert not any(p2['sessions']['book-v1-1']['current']['board'])
    checks['freshWinSurvivesRestart']=True
finally:
    (out/'acceptance.json').write_text(json.dumps({'checks':checks,'baseline':baseline,'baselineScope':'exact 1102103 unsigned artifact' if baseline=='rustore' else 'rebuilt 1103101 source, not byte-identical claim','network':'offline host guard','signature':'temporary CI-only signer','published':False},indent=2)+'\n')
    (out/'logcat.txt').write_text(adb('logcat','-d','-t','300'))
