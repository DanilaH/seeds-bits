package com.seedsbits.game.preview;

import android.Manifest;
import android.content.Intent;
import android.os.Build;
import android.os.Handler;
import android.os.Looper;
import com.getcapacitor.*;
import com.getcapacitor.annotation.CapacitorPlugin;
import com.getcapacitor.annotation.Permission;
import com.getcapacitor.annotation.PermissionCallback;
import ru.rustore.sdk.review.RuStoreReviewManager;
import ru.rustore.sdk.review.RuStoreReviewManagerFactory;
import ru.rustore.sdk.review.model.ReviewInfo;

@CapacitorPlugin(name="SeedsEngagement",permissions={@Permission(alias="notifications",strings={Manifest.permission.POST_NOTIFICATIONS})})
public class SeedsEngagementPlugin extends Plugin {
  static volatile boolean foreground, externalWindow;
  private volatile boolean reviewing;
  private boolean notificationActive;
  private final Handler handler=new Handler(Looper.getMainLooper());
  private PluginCall reviewCall;
  private volatile int reviewGeneration;
  private RuStoreReviewManager manager;
  private volatile ReviewInfo prepared;
  private long preparedAt, launchAt, focusSince;
  private boolean leftGameWindow, launched;
  private String phase="idle", token="", lastStatus="idle";
  private boolean supportedChannel() { return "rustore".equals(getContext().getString(R.string.artifact_channel)); }
  private boolean gameFocused() {
    return foreground && !getActivity().isFinishing() && !getActivity().isDestroyed() && getActivity().hasWindowFocus();
  }
  private JSObject reviewSnapshot() {
    return new JSObject().put("status",lastStatus).put("token",token).put("active",reviewing)
      .put("launched",launched).put("safeToResume",!reviewing && !"ready".equals(lastStatus) && gameFocused());
  }
  private void recoverLaunch(int generation) {
    if(!reviewing || !"launch".equals(phase) || generation!=reviewGeneration)return;
    long now=android.os.SystemClock.elapsedRealtime();
    if(!gameFocused()) { leftGameWindow=true;focusSince=0; }
    else {
      if(focusSince==0)focusSince=now;
      // The SDK uses an external store window. No finish()/Back/SDK cancellation:
      // only regain of the resumed GAME window can release a missing callback.
      if(now-focusSince>=1500 && (leftGameWindow || now-launchAt>=15000)) {
        finishReview(leftGameWindow?"recovered_foreground":"launch_timeout_focused");return;
      }
    }
    handler.postDelayed(()->recoverLaunch(generation),500);
  }
  @Override public void load() {foreground=true;SeedsDailyReminder.visit(getContext());SeedsDailyReminder.sync(getContext());}
  private boolean consumeEntry(Intent intent) {
    boolean entry=intent!=null && intent.getBooleanExtra("seeds_daily_notification",false);
    if(entry)intent.removeExtra("seeds_daily_notification");
    return entry;
  }
  @PluginMethod public void configuration(PluginCall call) {
    getActivity().runOnUiThread(()->call.resolve(new JSObject().put("available",true).put("reviewAvailable",supportedChannel()).put("reviewActive",reviewing && "launch".equals(phase)).put("reviewToken",token).put("granted",SeedsDailyReminder.allowed(getContext())).put("entry",consumeEntry(getActivity().getIntent()))));
  }
  @PluginMethod public void openNotificationSettings(PluginCall call) {
    getActivity().runOnUiThread(()->{
      try {
        Intent intent;
        if(Build.VERSION.SDK_INT>=26)intent=new Intent(android.provider.Settings.ACTION_APP_NOTIFICATION_SETTINGS).putExtra(android.provider.Settings.EXTRA_APP_PACKAGE,getContext().getPackageName());
        else intent=new Intent(android.provider.Settings.ACTION_APPLICATION_DETAILS_SETTINGS,android.net.Uri.parse("package:"+getContext().getPackageName()));
        getActivity().startActivity(intent);call.resolve();
      }catch(Exception error){call.reject("Notification settings unavailable");}
    });
  }
  @PluginMethod public void requestNotifications(PluginCall call) {
    android.util.Log.i("SeedsNotifications", "request_entered");
    getActivity().runOnUiThread(()->{
      try {
        if(reviewing || externalWindow){call.reject("External flow active","ENGAGEMENT_BUSY");return;}
        android.util.Log.i("SeedsNotifications", "request_on_main: " + getPermissionState("notifications"));
        if(getPermissionState("notifications")==null) {
          call.reject("Notification permission alias unavailable", "NOTIFICATION_PERMISSION");return;
        }
        if(getActivity().isFinishing() || getActivity().isDestroyed()) {
          call.reject("Activity unavailable", "NOTIFICATION_ACTIVITY");return;
        }
        if(Build.VERSION.SDK_INT>=33 && getPermissionState("notifications")!=PermissionState.GRANTED)
          {notificationActive=true;requestPermissionForAlias("notifications",call,"notificationPermission");}
        else notificationPermission(call);
      }catch(Exception error){notificationActive=false;android.util.Log.w("SeedsNotifications", "request_error: " + error.getClass().getSimpleName());call.reject("Notification request unavailable", "NOTIFICATION_REQUEST", error);}
    });
  }
  @PermissionCallback private void notificationPermission(PluginCall call) {
    notificationActive=false;
    android.util.Log.i("SeedsNotifications", "permission_callback");
    call.resolve(new JSObject().put("available",true).put("granted",SeedsDailyReminder.allowed(getContext())));
  }
  @Override protected void handleOnNewIntent(Intent intent) {
    if(consumeEntry(intent))notifyListeners("dailyOpen",new JSObject(),true);
  }
  @Override protected void handleOnResume() {foreground=true;SeedsDailyReminder.visit(getContext());SeedsDailyReminder.sync(getContext());}
  @Override protected void handleOnPause() {foreground=false;if("prepare".equals(phase))finishReview("backgrounded");}
  @Override protected void handleOnDestroy() {
    foreground=false;
    finishReview("destroyed");handler.removeCallbacksAndMessages(null);
  }
  @PluginMethod public void prepareReview(PluginCall call) {
    getActivity().runOnUiThread(()->{
      if(!supportedChannel()){call.resolve(new JSObject().put("status","unsupported_channel").put("launched",false));return;}
      if(reviewing || notificationActive || !gameFocused() || SeedsMonetizationPlugin.fullscreenActive){call.resolve(new JSObject().put("status","unavailable"));return;}
      prepared=null;preparedAt=0;launched=false;token=java.util.UUID.randomUUID().toString();
      reviewing=true;phase="prepare";reviewCall=call;final int generation=++reviewGeneration;
      handler.postDelayed(()->{if(generation==reviewGeneration && reviewing)finishReview("prepare_timeout");},10000);
      try {
        manager=RuStoreReviewManagerFactory.INSTANCE.create(getContext());
        manager.requestReviewFlow().addOnSuccessListener(info->handler.post(()->{
          if(generation!=reviewGeneration || !reviewing)return;
          if(!gameFocused()){finishReview("backgrounded");return;}
          preparedAt=android.os.SystemClock.elapsedRealtime();prepared=info;finishReview("ready");
        })).addOnFailureListener(error->handler.post(()->{if(generation==reviewGeneration)finishReview(reviewError(error));}));
      }catch(Exception error){finishReview(reviewError(error));}
    });
  }
  @PluginMethod public void reviewState(PluginCall call) {
    getActivity().runOnUiThread(()->{
      String requested=call.getString("token","");
      if(!requested.equals(token)){call.resolve(new JSObject().put("status","stale_token").put("safeToResume",false));return;}
      if(!reviewing && "ready".equals(lastStatus) && android.os.SystemClock.elapsedRealtime()-preparedAt>=15000 && gameFocused()) {prepared=null;lastStatus="launch_not_observed";}
      call.resolve(reviewSnapshot());
    });
  }
  @PluginMethod public void review(PluginCall call) {
    getActivity().runOnUiThread(()->{
      if(!supportedChannel()){call.resolve(new JSObject().put("status","unsupported_channel").put("launched",false));return;}
      if(reviewing || notificationActive || !gameFocused() || SeedsMonetizationPlugin.fullscreenActive || prepared==null || !token.equals(call.getString("token","")) ||
          android.os.SystemClock.elapsedRealtime()-preparedAt>=240000){call.resolve(new JSObject().put("status","invalid_info").put("launched",false));return;}
      reviewing=true;launched=true;phase="launch";externalWindow=true;reviewCall=call;
      final int generation=++reviewGeneration;
      launchAt=android.os.SystemClock.elapsedRealtime();focusSince=0;leftGameWindow=false;
      ReviewInfo info=prepared;prepared=null;
      handler.postDelayed(()->recoverLaunch(generation),500);
      try {
        manager.launchReviewFlow(info).addOnSuccessListener(unit->handler.post(()->{
          if(generation==reviewGeneration)finishReview("finished");
        })).addOnFailureListener(error->handler.post(()->{
          if(generation==reviewGeneration)finishReview(reviewError(error));
        }));
      }catch(Exception error){if(generation==reviewGeneration)finishReview(reviewError(error));}
    });
  }
  private String reviewError(Throwable error) {
    String name=error.getClass().getSimpleName();
    android.util.Log.i("SeedsReview","error_class="+name);
    // Core exception names are obfuscated by R8. Class identity survives it.
    if(error instanceof ru.rustore.sdk.review.errors.RuStoreReviewExists)return "exists";
    if(error instanceof ru.rustore.sdk.review.errors.RuStoreRequestLimitReached)return "limited";
    if(error instanceof ru.rustore.sdk.core.exception.RuStoreNotInstalledException)return "not_installed";
    if(error instanceof ru.rustore.sdk.core.exception.RuStoreUserUnauthorizedException)return "unauthorized";
    if(error instanceof ru.rustore.sdk.core.exception.RuStoreOutdatedException)return "outdated";
    if(error instanceof ru.rustore.sdk.review.errors.RuStoreInvalidReviewInfo)return "invalid_info";
    if(error instanceof ru.rustore.sdk.core.exception.RuStoreUserBannedException)return "user_banned";
    if(error instanceof ru.rustore.sdk.core.exception.RuStoreApplicationBannedException)return "app_banned";
    String message=error.getMessage();
    if(message!=null && (message.toLowerCase(java.util.Locale.ROOT).contains("not verified") ||
        message.toLowerCase(java.util.Locale.ROOT).contains("signature")))return "verification_failed";
    return "sdk_error";
  }
  private synchronized void finishReview(String status) {
    if(!reviewing)return;
    reviewing=false;externalWindow=false;phase="idle";reviewGeneration++;lastStatus=status;
    if(!"ready".equals(status)){prepared=null;preparedAt=0;}
    android.util.Log.i("SeedsReview","result="+status);
    PluginCall call=reviewCall;reviewCall=null;
    if(call!=null)call.resolve(reviewSnapshot());
  }
}
