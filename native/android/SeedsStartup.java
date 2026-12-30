package com.seedsbits.game.preview;

import android.content.Context;
import android.content.pm.PackageInfo;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import android.os.SystemClock;
import android.webkit.RenderProcessGoneDetail;
import android.webkit.WebView;
import com.getcapacitor.JSObject;
import com.getcapacitor.WebViewListener;
import java.util.UUID;

/** One Activity creation, including failures before the Capacitor bridge exists.
 * Confined to the UI thread. Independent of the game's saved event journal. */
final class SeedsStartup extends WebViewListener {
  private static final long TIMEOUT_MS = 12000;
  private final Context context;
  private final Handler handler = new Handler(Looper.getMainLooper());
  private final long created = SystemClock.elapsedRealtime();
  private final String id = UUID.randomUUID().toString();
  private String phase = "native", version = "unknown", uuidApi = "unknown";
  private String launch, screen, state;
  private boolean visible, js, ready, board, tap, interrupted, timedOut, destroyed;
  private long resumedAt = -1, activeMs;
  private String error, position;
  private final Runnable timeout = () -> {
    if (!destroyed && !ready && !timedOut && resumedAt >= 0) {
      timedOut = true;
      report("boot_timeout", "foreground_deadline");
    }
  };

  SeedsStartup(Context context) { this.context = context; }

  void start() {
    try {
      if (Build.VERSION.SDK_INT >= 26) {
        PackageInfo pkg = WebView.getCurrentWebViewPackage();
        if (pkg != null && pkg.versionName != null && pkg.versionName.matches("[0-9.]{1,40}"))
          version = pkg.versionName;
      }
    } catch (RuntimeException | LinkageError ignored) { /* Provider may be missing. */ }
    report("boot_start", null);
  }

  void resume() {
    if (destroyed || resumedAt >= 0) return;
    resumedAt = SystemClock.elapsedRealtime();
    if (!ready && !timedOut)
      handler.postDelayed(timeout, Math.max(0, TIMEOUT_MS - activeMs));
  }

  void pause() {
    if (resumedAt < 0) return;
    handler.removeCallbacks(timeout);
    activeMs += SystemClock.elapsedRealtime() - resumedAt;
    resumedAt = -1;
    if (!ready && !interrupted && !destroyed) {
      interrupted = true;
      report("boot_interrupted", "activity_pause");
    }
  }

  void destroy() {
    destroyed = true;
    handler.removeCallbacks(timeout);
  }

  @Override public void onPageCommitVisible(WebView view, String url) { visible = true; }
  @Override public boolean onRenderProcessGone(WebView view, RenderProcessGoneDetail detail) {
    fail(detail.didCrash() ? "renderer_crash" : "renderer_killed");
    return false; // Observing is not recovery. Preserve Capacitor's handling.
  }

  void fail(String reason) {
    if (destroyed || ready || error != null) return;
    error = reason;
    report("boot_error", reason);
  }

  // Never forward arbitrary JS text, messages, URLs, save data or stacks.
  void mark(String stage, String detail, String jsLaunch) {
    if (destroyed || stage == null || detail == null) return;
    if (ready) {
      if ("board".equals(stage) && !board) {
        board = true;
        report("boot_board_ready", null);
      } else if ("tap".equals(stage) && board && !tap) {
        tap = true;
        report("boot_first_tap", null);
      }
      return;
    }
    switch (stage) {
      case "js":
        if (js) return;
        js = true;
        phase = "script";
        if (detail.matches("native|random_values|limited")) uuidApi = detail;
        report("boot_js", null);
        break;
      case "phase":
        if (!detail.matches("modules|storage|settings|content|platform|save|services|route|render")) return;
        phase = detail;
        if (launch == null && jsLaunch != null &&
            jsLaunch.matches("[0-9a-f]{8}-[0-9a-f]{4}-4[0-9a-f]{3}-[89ab][0-9a-f]{3}-[0-9a-f]{12}"))
          launch = jsLaunch;
        break;
      case "error":
        if (error != null || detail.length() > 40) return;
        String[] parts = detail.split("@", -1);
        if (!parts[0].matches("script_load|syntax|type|reference|security|quota|range|rejection|exception")) return;
        if (parts.length == 2 && parts[1].matches("[0-9]{1,7}:[0-9]{1,7}"))
          position = parts[1];
        fail(parts[0]);
        break;
      case "ready":
        if (!detail.matches("(home|board|lesson|result)_(normal|save_failed|protected|warning)")) return;
        ready = true;
        handler.removeCallbacks(timeout);
        screen = detail.substring(0, detail.indexOf('_'));
        state = detail.substring(detail.indexOf('_') + 1);
        phase = "ready";
        report("boot_ready", null);
        break;
    }
  }

  private void report(String name, String reason) {
    try {
      long now = SystemClock.elapsedRealtime();
      JSObject data = new JSObject();
      data.put("boot_id", id);
      data.put("phase", phase);
      data.put("elapsed_ms", now - created);
      data.put("foreground_ms", activeMs + (resumedAt < 0 ? 0 : now - resumedAt));
      data.put("android_api", Build.VERSION.SDK_INT);
      data.put("webview_version", version);
      data.put("webview_major", version.split("\\.")[0]);
      data.put("page_visible", visible);
      data.put("uuid_api", uuidApi);
      data.put("timed_out", timedOut);
      if (reason != null) data.put("reason", reason);
      if (position != null && "boot_error".equals(name)) data.put("js_position", position);
      if (launch != null) data.put("launch", launch);
      if (screen != null) data.put("entry_screen", screen);
      if (state != null) data.put("entry_state", state);
      SeedsApplication.report(context, name, data);
    } catch (RuntimeException | LinkageError ignored) { /* Diagnostics must not gate play. */ }
  }
}
