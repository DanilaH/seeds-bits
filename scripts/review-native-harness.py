"""Compile the actual engagement plugin against controlled Android/RuStore doubles."""
from pathlib import Path
import tempfile, subprocess, json, shutil
with tempfile.TemporaryDirectory(prefix='seeds-review51-') as tmp:
 root=Path(tmp)
 def put(p,s):
  p=root/'src'/p;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(s)
 put('android/Manifest.java','package android;public class Manifest{public static class permission{public static final String POST_NOTIFICATIONS="notifications";}}')
 put('android/content/Intent.java','package android.content;public class Intent{public Intent(){}public Intent(String a){}public Intent(String a,android.net.Uri u){}public Intent putExtra(String k,String v){return this;}public boolean getBooleanExtra(String k,boolean d){return d;}public void removeExtra(String k){}}')
 put('android/net/Uri.java','package android.net;public class Uri{public static Uri parse(String s){return new Uri();}}')
 put('android/provider/Settings.java','package android.provider;public class Settings{public static String ACTION_APP_NOTIFICATION_SETTINGS="",EXTRA_APP_PACKAGE="",ACTION_APPLICATION_DETAILS_SETTINGS="";}')
 put('android/content/Context.java','package android.content;public class Context{public String channel="rustore";public String getString(int n){return channel;}public String getPackageName(){return "com.seedsbits.game.preview";}}')
 put('android/app/Activity.java','package android.app;public class Activity{public boolean focused=true,finishing=false,destroyed=false,deferUi=false;public java.util.ArrayDeque<Runnable> ui=new java.util.ArrayDeque<>();public boolean hasWindowFocus(){return focused;}public boolean isFinishing(){return finishing;}public boolean isDestroyed(){return destroyed;}public void runOnUiThread(Runnable r){if(deferUi)ui.add(r);else r.run();}public void drainUi(){while(!ui.isEmpty())ui.remove().run();}public void startActivity(android.content.Intent i){}public android.content.Intent getIntent(){return new android.content.Intent();}}')
 put('android/os/Build.java','package android.os;public class Build{public static class VERSION{public static int SDK_INT=35;}}')
 put('android/os/Looper.java','package android.os;public class Looper{public static Looper getMainLooper(){return new Looper();}}')
 put('android/os/SystemClock.java','package android.os;public class SystemClock{public static long now=1;public static long elapsedRealtime(){return now;}}')
 put('android/os/Handler.java','''package android.os;import java.util.*;public class Handler{
 record Entry(long at,Runnable run){}static List<Entry> q=new ArrayList<>();public Handler(Looper l){}public void post(Runnable r){r.run();}public void postDelayed(Runnable r,long ms){q.add(new Entry(SystemClock.now+ms,r));}public void removeCallbacksAndMessages(Object o){q.clear();}
 public static void advance(long ms){long end=SystemClock.now+ms;while(true){Entry n=q.stream().min(Comparator.comparingLong(Entry::at)).orElse(null);if(n==null||n.at>end)break;q.remove(n);SystemClock.now=n.at;n.run.run();}SystemClock.now=end;}public static void reset(){q.clear();SystemClock.now=1;}}''')
 put('android/util/Log.java','package android.util;public class Log{public static int i(String t,String s){return 0;}public static int w(String t,String s){return 0;}}')
 for name,body in [('CapacitorPlugin','String name(); Permission[] permissions() default {};'),('Permission','String alias();String[] strings();'),('PermissionCallback','')]:put('com/getcapacitor/annotation/'+name+'.java','package com.getcapacitor.annotation;public @interface '+name+'{'+body+'}')
 put('com/getcapacitor/PluginMethod.java','package com.getcapacitor;public @interface PluginMethod{}')
 put('com/getcapacitor/PermissionState.java','package com.getcapacitor;public enum PermissionState{GRANTED,DENIED}')
 put('com/getcapacitor/JSObject.java','package com.getcapacitor;public class JSObject extends java.util.HashMap<String,Object>{public JSObject put(String k,Object v){super.put(k,v);return this;}}')
 put('com/getcapacitor/PluginCall.java','''package com.getcapacitor;public class PluginCall{public int replies;public JSObject result=new JSObject(),data=new JSObject();public String getString(String k,String d){return (String)data.getOrDefault(k,d);}public void resolve(JSObject r){replies++;result=r;}public void resolve(){replies++;}public void reject(String s,String c){replies++;}public void reject(String s,String c,Exception e){replies++;}public void reject(String s){replies++;}}''')
 put('com/getcapacitor/Plugin.java','''package com.getcapacitor;public class Plugin{public android.content.Context context=new android.content.Context();public android.app.Activity activity=new android.app.Activity();public android.content.Context getContext(){return context;}public android.app.Activity getActivity(){return activity;}public void load(){}protected void handleOnResume(){}protected void handleOnPause(){}protected void handleOnDestroy(){}protected void handleOnNewIntent(android.content.Intent i){}public void notifyListeners(String s,JSObject o,boolean b){}public PermissionState getPermissionState(String s){return PermissionState.GRANTED;}public void requestPermissionForAlias(String s,PluginCall c,String cb){}}''')
 pkg='com/seedsbits/game/preview/'
 put(pkg+'R.java','package com.seedsbits.game.preview;public class R{public static class string{public static int artifact_channel;}}')
 put(pkg+'SeedsDailyReminder.java','package com.seedsbits.game.preview;public class SeedsDailyReminder{public static void visit(android.content.Context c){}public static void sync(android.content.Context c){}public static boolean allowed(android.content.Context c){return true;}}')
 put(pkg+'SeedsMonetizationPlugin.java','package com.seedsbits.game.preview;public class SeedsMonetizationPlugin{public static boolean fullscreenActive;}')
 put('ru/rustore/sdk/review/model/ReviewInfo.java','package ru.rustore.sdk.review.model;public class ReviewInfo{}')
 put('ru/rustore/sdk/review/Task.java','''package ru.rustore.sdk.review;import java.util.function.Consumer;public class Task<T>{public Consumer<T> success;public Consumer<Throwable> failure;public Task<T> addOnSuccessListener(Consumer<T> c){success=c;return this;}public Task<T> addOnFailureListener(Consumer<Throwable> c){failure=c;return this;}public void ok(T v){success.accept(v);}public void fail(Throwable t){failure.accept(t);}}''')
 put('ru/rustore/sdk/review/RuStoreReviewManager.java','''package ru.rustore.sdk.review;import ru.rustore.sdk.review.model.ReviewInfo;public class RuStoreReviewManager{public Task<ReviewInfo> prepare=new Task<>();public Task<Object> launch=new Task<>();public int calls;public Task<ReviewInfo> requestReviewFlow(){return prepare;}public Task<Object> launchReviewFlow(ReviewInfo i){calls++;return launch;}}''')
 put('ru/rustore/sdk/review/RuStoreReviewManagerFactory.java','''package ru.rustore.sdk.review;public class RuStoreReviewManagerFactory{public static RuStoreReviewManagerFactory INSTANCE=new RuStoreReviewManagerFactory();public static RuStoreReviewManager manager=new RuStoreReviewManager();public RuStoreReviewManager create(android.content.Context c){return manager;}}''')
 for package,names in [('ru.rustore.sdk.core.exception',['RuStoreNotInstalledException','RuStoreUserUnauthorizedException','RuStoreOutdatedException','RuStoreUserBannedException','RuStoreApplicationBannedException']),('ru.rustore.sdk.review.errors',['RuStoreReviewExists','RuStoreRequestLimitReached','RuStoreInvalidReviewInfo'])]:
  for name in names:put(package.replace('.','/')+'/'+name+'.java','package '+package+';public class '+name+' extends RuntimeException{}')
 put(pkg+'SeedsEngagementPlugin.java',Path('native/android/SeedsEngagementPlugin.java').read_text())
 put(pkg+'Harness.java','''package com.seedsbits.game.preview;
import com.getcapacitor.*;import android.os.Handler;import ru.rustore.sdk.review.*;import ru.rustore.sdk.review.model.ReviewInfo;import ru.rustore.sdk.core.exception.*;import ru.rustore.sdk.review.errors.*;
public class Harness{
 static SeedsEngagementPlugin p;static RuStoreReviewManager m;static String token;static void check(String n,boolean b){if(!b)throw new AssertionError(n);System.out.println(n+"|true");}
 static void fresh(){Handler.reset();m=new RuStoreReviewManager();RuStoreReviewManagerFactory.manager=m;p=new SeedsEngagementPlugin();p.load();SeedsMonetizationPlugin.fullscreenActive=false;}
 static PluginCall prepare(){PluginCall c=new PluginCall();p.prepareReview(c);return c;}
 static PluginCall ready(){PluginCall c=prepare();m.prepare.ok(new ReviewInfo());token=(String)c.result.get("token");return c;}
 static PluginCall launch(){PluginCall c=new PluginCall();c.data.put("token",token);p.review(c);return c;}
 static PluginCall state(){PluginCall c=new PluginCall();c.data.put("token",token);p.reviewState(c);return c;}
 public static void main(String[] args){
 fresh();PluginCall a=prepare();Handler.advance(10001);check("prepare_lost_callback_deadline",a.result.get("status").equals("prepare_timeout"));m.prepare.ok(new ReviewInfo());check("prepare_late_reply_ignored",a.replies==1);
 fresh();a=prepare();p.handleOnPause();m.prepare.ok(new ReviewInfo());check("background_cancels_preparation",a.result.get("status").equals("backgrounded")&&a.replies==1);
 fresh();a=prepare();m.prepare.fail(new RuStoreNotInstalledException());check("missing_store_classified",a.result.get("status").equals("not_installed"));
 fresh();a=prepare();m.prepare.fail(new RuStoreReviewExists());check("exists_classified",a.result.get("status").equals("exists"));
 Throwable[] errors={new RuStoreUserUnauthorizedException(),new RuStoreOutdatedException(),new RuStoreUserBannedException(),new RuStoreApplicationBannedException(),new RuStoreRequestLimitReached(),new RuStoreInvalidReviewInfo(),new RuntimeException()};
 String[] statuses={"unauthorized","outdated","user_banned","app_banned","limited","invalid_info","sdk_error"};
 for(int i=0;i<errors.length;i++){fresh();a=prepare();m.prepare.fail(errors[i]);check("typed_sdk_error_"+statuses[i],statuses[i].equals(a.result.get("status")));}
 fresh();ready();p.activity.deferUi=true;PluginCall queuedLaunch=launch(),queuedConfig=new PluginCall();p.configuration(queuedConfig);boolean queued=queuedConfig.replies==0;p.activity.drainUi();check("configuration_follows_queued_launch_on_ui",queued && Boolean.TRUE.equals(queuedConfig.result.get("reviewActive")) && token.equals(queuedConfig.result.get("reviewToken")));m.launch.ok(new Object());
 fresh();ready();PluginCall b=launch();PluginCall config=new PluginCall();p.configuration(config);check("WebView_configuration_restores_active_token",Boolean.TRUE.equals(config.result.get("reviewActive")) && token.equals(config.result.get("reviewToken")));m.launch.ok(new Object());m.launch.fail(new RuStoreInvalidReviewInfo());check("terminal_callback_exactly_once",b.result.get("status").equals("finished")&&b.replies==1);
 fresh();ready();b=launch();p.activity.focused=false;p.handleOnPause();Handler.advance(120000);check("deadline_does_not_close_external_window",b.replies==0&&SeedsEngagementPlugin.externalWindow);
 p.activity.focused=true;p.handleOnResume();Handler.advance(2000);check("foreground_focus_recovers_lost_callback",b.result.get("status").equals("recovered_foreground")&&!SeedsEngagementPlugin.externalWindow);
 Task<Object> old=m.launch;PluginCall next=prepare();old.ok(new Object());check("old_launch_callback_cannot_finish_new_prepare",next.replies==0);m.prepare.ok(new ReviewInfo());
 fresh();ready();b=launch();Handler.advance(18000);check("never_opened_launch_recovers_focused_game",b.result.get("status").equals("launch_timeout_focused"));
 fresh();ready();p.handleOnPause();b=launch();check("prelaunch_background_proves_not_launched",Boolean.FALSE.equals(b.result.get("launched"))&&m.calls==0);
 fresh();ready();Handler.advance(240000);b=launch();check("expired_info_not_launched",b.result.get("status").equals("invalid_info")&&m.calls==0);
 fresh();ready();Handler.advance(16000);check("lost_dispatch_invalidates_prepared_info",state().result.get("status").equals("launch_not_observed"));b=launch();check("late_dispatch_cannot_open_after_recovery",m.calls==0);
 fresh();ready();b=launch();p.handleOnDestroy();check("destroy_resolves_call_once",b.result.get("status").equals("destroyed")&&b.replies==1);m.launch.ok(new Object());check("destroy_ignores_callback",b.replies==1);
 fresh();p.context.channel="nashstore";a=prepare();check("other_channel_no_review",a.result.get("status").equals("unsupported_channel"));
 fresh();SeedsMonetizationPlugin.fullscreenActive=true;a=prepare();check("ad_and_review_are_mutually_exclusive",a.result.get("status").equals("unavailable"));
 fresh();a=prepare();m.prepare.fail(new RuntimeException("Application signature not correct"));check("verification_error_sanitized",a.result.get("status").equals("verification_failed"));
 }
}''')
 compiler=['javac'] if shutil.which('javac') else ['java','-m','jdk.compiler/com.sun.tools.javac.Main']
 subprocess.run([*compiler,'-d',str(root/'classes'),*[str(f) for f in (root/'src').rglob('*.java')]],check=True)
 r=subprocess.run(['java','-cp',str(root/'classes'),'com.seedsbits.game.preview.Harness'],check=True,capture_output=True,text=True)
 cases=[{'case':line.split('|')[0],'passed':line.endswith('|true')}for line in r.stdout.splitlines()]
 out=Path('test-results/review51/native-controlled.json');out.parent.mkdir(parents=True,exist_ok=True);out.write_text(json.dumps({'method':'actual SeedsEngagementPlugin.java, controlled Android/RuStore doubles; no real form inference','cases':cases},indent=2))
 print(r.stdout);assert all(x['passed'] for x in cases)
