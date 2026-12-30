"""Compile production startup telemetry with deterministic Android and SDK doubles.

Requires npm ci for Capacitor's WebViewListener. No WebView renderer or network.
"""
from pathlib import Path
import json
import shutil
import subprocess
import tempfile

package = "com/seedsbits/game/preview/"
capacitor = Path("node_modules/@capacitor/android/capacitor/src/main/java/com/getcapacitor")

with tempfile.TemporaryDirectory(prefix="seeds-startup-") as tmp:
    root = Path(tmp)

    def put(name, code):
        dest = root / "src" / name
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(code)

    for name in ["SeedsStartup.java", "SeedsStartupPlugin.java"]:
        put(package + name, (Path("native/android") / name).read_text())
    for name in ["WebViewListener.java", "PluginMethod.java", "annotation/CapacitorPlugin.java", "annotation/Permission.java"]:
        put("com/getcapacitor/" + name, (capacitor / name).read_text())
    put("android/content/Intent.java", "package android.content; public class Intent {}")

    put("android/content/Context.java", """package android.content;
public class Context { public Context getApplicationContext() { return this; } }""")
    put("android/content/pm/PackageInfo.java", """package android.content.pm;
public class PackageInfo { public String versionName = "89.0.4389.105"; }""")
    put("android/os/Build.java", """package android.os;
public class Build { public static class VERSION { public static int SDK_INT = 29; } }""")
    put("android/os/SystemClock.java", """package android.os;
public class SystemClock {
  static long now = 1000;
  public static long elapsedRealtime() { return now; }
}""")
    put("android/os/Looper.java", """package android.os;
public class Looper { public static Looper getMainLooper() { return new Looper(); } }""")
    put("android/os/Handler.java", """package android.os;
import java.util.*;
public class Handler {
  private record Task(long at, Runnable action) {}
  private static final List<Task> tasks = new ArrayList<>();
  public Handler(Looper looper) {}
  public boolean post(Runnable r) { return postDelayed(r, 0); }
  public boolean postDelayed(Runnable r, long delay) {
    return tasks.add(new Task(SystemClock.now + delay, r));
  }
  public void removeCallbacks(Runnable r) { tasks.removeIf(t -> t.action == r); }
  public static void advance(long ms) {
    long end = SystemClock.now + ms;
    while (!tasks.isEmpty()) {
      Task next = Collections.min(tasks, Comparator.comparingLong(Task::at));
      if (next.at > end) break;
      tasks.remove(next);
      SystemClock.now = next.at;
      next.action.run();
    }
    SystemClock.now = end;
  }
}""")
    put("android/webkit/WebView.java", """package android.webkit;
import android.content.pm.PackageInfo;
public class WebView {
  public static boolean unavailable;
  public static PackageInfo getCurrentWebViewPackage() {
    if (android.os.Build.VERSION.SDK_INT < 26) throw new AssertionError("API 26+");
    if (unavailable) throw new IllegalStateException("provider unavailable");
    return new PackageInfo();
  }
}""")
    put("android/webkit/RenderProcessGoneDetail.java", """package android.webkit;
public class RenderProcessGoneDetail {
  public boolean didCrash() { return true; }
}""")

    put("com/getcapacitor/JSObject.java", """package com.getcapacitor;
public class JSObject extends java.util.HashMap<String, Object> {
  public JSObject put(String key, Object value) { super.put(key, value); return this; }
}""")
    put("com/getcapacitor/PluginCall.java", """package com.getcapacitor;
public class PluginCall {
  public JSObject data = new JSObject();
  public int replies;
  public String getString(String key, String fallback) {
    return data.get(key) instanceof String s ? s : fallback;
  }
  public String getString(String key) { return getString(key, null); }
  public void resolve() { replies++; }
}""")
    put(package + "SeedsApplication.java", """package com.seedsbits.game.preview;
import android.content.Context;
import com.getcapacitor.JSObject;
import java.util.*;
class SeedsApplication {
  record Event(String name, JSObject data) {}
  static final List<Event> events = new ArrayList<>();
  static boolean fail;
  static void report(Context context, String name, JSObject data) {
    if (fail) throw new IllegalStateException("SDK offline");
    JSObject copy = new JSObject();
    copy.putAll(data);
    events.add(new Event(name, copy));
  }
}""")
    put("com/getcapacitor/Plugin.java", """package com.getcapacitor;
public class Plugin {
  public android.content.Context activity;
  public android.content.Context getActivity() { return activity; }
}""")
    put(package + "MainActivity.java", """package com.seedsbits.game.preview;
import android.os.*;
public class MainActivity extends android.content.Context {
  final SeedsStartup startup = new SeedsStartup(this);
  public void runOnUiThread(Runnable r) { new Handler(Looper.getMainLooper()).post(r); }
}""")
    put(package + "Harness.java", """package com.seedsbits.game.preview;
import android.os.*;
import android.webkit.*;
import com.getcapacitor.*;
import com.getcapacitor.annotation.CapacitorPlugin;
import static com.seedsbits.game.preview.SeedsApplication.events;

public class Harness {
  static final String LAUNCH = "69ee5f27-4662-4c6f-87d5-d786e40d5a68";
  static final String PRIVATE = "https://example.invalid/should-not-leak";
  static void check(String name, boolean ok) {
    if (!ok) throw new AssertionError(name + ": " + events);
    System.out.println(name + "|true");
  }
  static long count(String name) {
    return events.stream().filter(e -> name.equals(e.name())).count();
  }
  static JSObject event(String name) {
    return events.stream().filter(e -> name.equals(e.name()))
      .findFirst().orElseThrow(() -> new AssertionError("Missing " + name + ": " + events)).data();
  }
  static MainActivity fresh() {
    events.clear();
    MainActivity activity = new MainActivity();
    activity.startup.start();
    return activity;
  }
  public static void main(String[] args) throws Exception {
    MainActivity activity = fresh();
    SeedsStartup s = activity.startup;
    check("boot_before_bridge", events.size() == 1 && count("boot_start") == 1);
    check("capacitor_dispatch_contract",
      "SeedsStartup".equals(SeedsStartupPlugin.class.getAnnotation(CapacitorPlugin.class).name())
      && SeedsStartupPlugin.class.getMethod("mark", PluginCall.class).isAnnotationPresent(PluginMethod.class));
    SeedsStartupPlugin plugin = new SeedsStartupPlugin();
    plugin.activity = activity;
    s.resume();
    PluginCall bad = new PluginCall();
    bad.data.put("detail", PRIVATE).put("launch", PRIVATE);
    plugin.mark(bad);
    Handler.advance(0);
    s.mark(PRIVATE, PRIVATE, PRIVATE);
    check("ignore_missing_and_unknown_stages", bad.replies == 1 && events.size() == 1);
    PluginCall js = new PluginCall();
    js.data.put("stage", "js").put("detail", "random_values");
    plugin.mark(js);
    check("bridge_posts_to_ui", js.replies == 1 && count("boot_js") == 0);
    Handler.advance(0);
    s.mark("js", "native", null);
    check("js_once", count("boot_js") == 1);
    s.onPageCommitVisible(new WebView(), PRIVATE);
    s.mark("phase", "storage", PRIVATE);
    s.mark("phase", PRIVATE, PRIVATE);
    s.mark("ready", PRIVATE, PRIVATE);
    s.mark("error", PRIVATE, PRIVATE);
    s.mark("board", "", null);
    s.mark("tap", "", null);
    check("no_arbitrary_details_or_premature_success", events.size() == 2);
    s.mark("phase", "save", LAUNCH);
    Handler.advance(5000);
    s.pause();
    s.pause();
    Handler.advance(60000);
    check("single_pause_no_background_timeout",
      count("boot_interrupted") == 1 && count("boot_timeout") == 0);
    s.resume();
    Handler.advance(6999);
    check("no_early_timeout", count("boot_timeout") == 0);
    Handler.advance(1);
    check("timeout_after_cumulative_twelve_seconds", count("boot_timeout") == 1);
    s.pause();
    s.resume();
    Handler.advance(15000);
    check("timeout_is_once", count("boot_timeout") == 1 && count("boot_interrupted") == 1);
    s.mark("ready", "home_protected", null);
    s.mark("ready", "board_normal", null);
    s.mark("tap", "", null);
    check("late_ready_once_no_premature_tap", count("boot_ready") == 1 && count("boot_first_tap") == 0);
    for (String stage : new String[]{"board","board","tap","tap","error"}) s.mark(stage, "type", null);
    check("first_board_then_tap_once", count("boot_board_ready") == 1
      && count("boot_first_tap") == 1 && count("boot_error") == 0);
    check("never_report_url_or_invalid_details", !events.toString().contains(PRIVATE));
    Object id = event("boot_start").get("boot_id");
    check("correlate_activity", id != null && events.stream().allMatch(e -> id.equals(e.data().get("boot_id"))));
    JSObject slow = event("boot_timeout");
    check("foreground_time_and_last_phase", "save".equals(slow.get("phase"))
      && LAUNCH.equals(slow.get("launch")) && "foreground_deadline".equals(slow.get("reason"))
      && Long.valueOf(12000).equals(slow.get("foreground_ms")) && Long.valueOf(72000).equals(slow.get("elapsed_ms")));
    check("provider_and_capabilities", "89.0.4389.105".equals(slow.get("webview_version"))
      && "89".equals(slow.get("webview_major")) && Integer.valueOf(29).equals(slow.get("android_api"))
      && "random_values".equals(slow.get("uuid_api")) && Boolean.TRUE.equals(slow.get("page_visible")));
    JSObject recovered = event("boot_ready");
    check("late_recovery_preserves_first_entry", Boolean.TRUE.equals(recovered.get("timed_out"))
      && "protected".equals(recovered.get("entry_state")) && "home".equals(recovered.get("entry_screen")));
    s.destroy();

    s = fresh().startup;
    check("new_activity_new_boot", !id.equals(event("boot_start").get("boot_id")));
    s.resume();
    s.mark("js", PRIVATE, null);
    s.mark("phase", "modules", PRIVATE);
    s.mark("error", "syntax@1:3456", null);
    check("numeric_bundle_position", "1:3456".equals(event("boot_error").get("js_position")));
    s.mark("error", "type", null);
    Handler.advance(12000);
    check("first_error_and_timeout", count("boot_error") == 1 && count("boot_timeout") == 1
      && "syntax".equals(event("boot_error").get("reason"))
      && "modules".equals(event("boot_error").get("phase")) && !events.toString().contains(PRIVATE));
    s.destroy();

    s = fresh().startup;
    s.resume();
    s.pause();
    s.destroy();
    s.resume();
    s.mark("ready", "board_normal", null);
    Handler.advance(20000);
    check("abandoned_boot_not_timeout", events.size() == 2 && count("boot_interrupted") == 1
      && "native".equals(event("boot_interrupted").get("phase")));

    s = fresh().startup;
    s.resume();
    s.mark("ready", "board_normal", null);
    Handler.advance(20000);
    s.pause();
    check("successful_boot_cancels_timeout", events.size() == 2 && count("boot_ready") == 1
      && Boolean.FALSE.equals(event("boot_ready").get("timed_out")));
    s.destroy();

    s = fresh().startup;
    boolean consumed = s.onRenderProcessGone(new WebView(), new RenderProcessGoneDetail());
    check("renderer_crash_observed_only", !consumed && "renderer_crash".equals(event("boot_error").get("reason")));
    s.destroy();

    Build.VERSION.SDK_INT = 24;
    s = fresh().startup;
    check("pre_26_skip_provider_api", "unknown".equals(event("boot_start").get("webview_version")));
    s.destroy();
    Build.VERSION.SDK_INT = 30;
    WebView.unavailable = true;
    s = fresh().startup;
    check("provider_query_failure_optional", "unknown".equals(event("boot_start").get("webview_major")));
    s.destroy();
    WebView.unavailable = false;

    SeedsApplication.fail = true;
    activity = fresh();
    plugin.activity = activity;
    activity.startup.resume();
    PluginCall failed = new PluginCall();
    failed.data.put("stage", "js").put("detail", "native");
    plugin.mark(failed);
    Handler.advance(0);
    SeedsApplication.fail = false;
    activity.startup.mark("ready", "board_normal", null);
    Handler.advance(20000);
    check("report_failure_never_blocks_game", failed.replies == 1 && events.size() == 1
      && "native".equals(event("boot_ready").get("uuid_api")));
    activity.startup.destroy();
  }
}""")

    compiler = ["javac"] if shutil.which("javac") else ["java", "-m", "jdk.compiler/com.sun.tools.javac.Main"]
    sources = [str(path) for path in (root / "src").rglob("*.java")]
    subprocess.run([*compiler, "-d", root / "classes", *sources], check=True)
    process = subprocess.run(
        ["java", "-cp", root / "classes", "com.seedsbits.game.preview.Harness"],
        check=True, stdout=subprocess.PIPE, text=True, timeout=30,
    )
    results = [{"case": line.split("|")[0], "passed": line.endswith("|true")}
               for line in process.stdout.splitlines()]
    output = Path("test-results/startup-native.json")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(json.dumps({
        "method": "Production startup classes with Android, bridge and report doubles. No real SDK delivery.",
        "results": results,
    }, indent=2) + "\n")
    print(process.stdout)
    assert results and all(case["passed"] for case in results)
