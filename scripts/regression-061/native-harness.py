"""Compile unmodified native bridge against deterministic Android/SDK doubles.
Tests bridge state transitions, not real Android drawing/network/SDK compliance.
"""
from pathlib import Path
import subprocess,json,shutil
root=Path('/tmp/seeds-native-regression061');root.mkdir(exist_ok=True)
Path('test-results/regression-061').mkdir(parents=True,exist_ok=True)
def put(path,body):
 p=root/'src'/path;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(body)
put('com/seedsbits/game/preview/SeedsEngagementPlugin.java','package com.seedsbits.game.preview;public class SeedsEngagementPlugin{static boolean externalWindow;}')
for a in ['NonNull','Nullable']:
 put(f'androidx/annotation/{a}.java',f'package androidx.annotation; public @interface {a} {{}}')
put('android/content/SharedPreferences.java','''package android.content; import java.util.*; public class SharedPreferences { public Map<String,Object> data=new HashMap<>(),durable=new HashMap<>();public Map<String,Object> getAll(){return data;} public boolean fail=false; public boolean contains(String k){return data.containsKey(k);}public String getString(String k,String d){return (String)data.getOrDefault(k,d);}public long getLong(String k,long d){return ((Number)data.getOrDefault(k,d)).longValue();} public Editor edit(){return new Editor();} public class Editor {Map<String,Object> pending=new HashMap<>();Set<String>removed=new HashSet<>();public Editor putString(String k,String v){pending.put(k,v);return this;}public Editor putLong(String k,long v){pending.put(k,v);return this;}public Editor remove(String k){removed.add(k);return this;}public Editor clear(){removed.addAll(data.keySet());return this;}public boolean commit(){for(String k:removed)data.remove(k);data.putAll(pending);if(fail)return false;durable.clear();durable.putAll(data);return true;}public void apply(){commit();}}}''')
put('android/content/Context.java','''package android.content;
import android.content.pm.PackageManager;import android.content.res.Resources;import java.io.File;import java.nio.file.Files;
public class Context {
 public static final int MODE_PRIVATE=0;
 public SharedPreferences prefs=new SharedPreferences();
 public java.util.Map<String,SharedPreferences> groups=new java.util.HashMap<>();
 public PackageManager packages=new PackageManager();
 public File noBackup;
 public Context(){try{noBackup=Files.createTempDirectory("seeds-install-").toFile();}catch(Exception e){throw new RuntimeException(e);}}
 public SharedPreferences getSharedPreferences(String n,int m){return n.equals("seeds-monetization")?prefs:groups.computeIfAbsent(n,k->new SharedPreferences());}
 public String getString(int id){return switch(id){case 1->"";case 6->"preview";case 7->"rustore";default->"configured";};}
 public Resources getResources(){return new Resources();}
 public PackageManager getPackageManager(){return packages;}
 public String getPackageName(){return "com.seedsbits.game.preview";}
 public File getNoBackupFilesDir(){return noBackup;}
}''')
put('android/content/pm/PackageInfo.java','package android.content.pm;public class PackageInfo{public long firstInstallTime=1,lastUpdateTime=1;}')
put('android/content/pm/InstallSourceInfo.java','''package android.content.pm;
public class InstallSourceInfo {
 public String initiating,installing;
 public String getInitiatingPackageName(){return initiating;}
 public String getInstallingPackageName(){return installing;}
}''')
put('android/content/pm/PackageManager.java','''package android.content.pm;
public class PackageManager {
 public static class NameNotFoundException extends Exception {}
 public PackageInfo info=new PackageInfo();
 public InstallSourceInfo source=new InstallSourceInfo();
 public PackageInfo getPackageInfo(String app,int flags)throws NameNotFoundException{return info;}
 public InstallSourceInfo getInstallSourceInfo(String app)throws NameNotFoundException{return source;}
 public String getInstallerPackageName(String app){return source.installing;}
}''')
put('android/content/res/Resources.java','''package android.content.res;public class Resources {public static float density=1;public boolean getBoolean(int i){return true;}public Metrics getDisplayMetrics(){return new Metrics();}public Configuration getConfiguration(){return new Configuration();}public static class Metrics{public float density=Resources.density;}}''')
put('android/content/res/Configuration.java','package android.content.res;public class Configuration{public android.os.LocaleList getLocales(){return new android.os.LocaleList();}}')
put('android/os/LocaleList.java','package android.os;public class LocaleList{public int size(){return 1;}public java.util.Locale get(int i){return java.util.Locale.forLanguageTag("es-MX");}}')
put('android/os/Build.java','package android.os;public class Build{public static class VERSION{public static int SDK_INT=35;}public static class VERSION_CODES{public static final int R=30;}}')
put('android/util/AtomicFile.java','''package android.util;
import java.io.*;import java.nio.file.Files;
public class AtomicFile {
 private final File file;
 public AtomicFile(File file){this.file=file;}
 public byte[] readFully()throws IOException{return Files.readAllBytes(file.toPath());}
 public FileOutputStream startWrite()throws IOException{return new FileOutputStream(file);}
 public void finishWrite(FileOutputStream output)throws IOException{output.close();}
 public void failWrite(FileOutputStream output){try{output.close();}catch(IOException ignored){}}
}''')
put('android/os/Looper.java','package android.os;public class Looper {public static Looper getMainLooper(){return new Looper();}}')
put('android/os/Handler.java','''package android.os;import java.util.*;public class Handler {public static List<Runnable> tasks=new ArrayList<>();public Handler(Looper l){}public void post(Runnable r){r.run();}public void postDelayed(Runnable r,long m){tasks.add(r);}public void removeCallbacks(Runnable r){tasks.remove(r);}public void removeCallbacksAndMessages(Object x){tasks.clear();}public static void fire(){for(Runnable r:new ArrayList<>(tasks))r.run();tasks.clear();}}''')
put('android/os/SystemClock.java','package android.os;public class SystemClock {public static long now=1000000;public static long elapsedRealtime(){return now;}}')
put('android/R.java','package android;public class R {public static class id {public static int content=1;}}')
put('android/view/View.java','''package android.view;public class View {public interface OnLayoutChangeListener{void onLayoutChange(View v,int l,int t,int r,int b,int ol,int ot,int or_,int ob);}public void addOnLayoutChangeListener(OnLayoutChangeListener listener){}public void removeOnLayoutChangeListener(OnLayoutChangeListener listener){}public static int GONE=8,VISIBLE=0;public int visibility=VISIBLE;public ViewGroup parent;public Object layoutParams;public static boolean deferDraw;public boolean layoutPending;public int laidOutTop,laidOutLeft;public int width=390,height=844,screenX,screenY;public int getVisibility(){return visibility;}public int getPaddingLeft(){return 0;}public int getPaddingRight(){return 0;}public int getPaddingTop(){return 0;}public int getPaddingBottom(){return 0;}public int getLeft(){return layoutParams instanceof android.widget.FrameLayout.LayoutParams?((android.widget.FrameLayout.LayoutParams)layoutParams).leftMargin:0;}public int getTop(){return layoutParams instanceof android.widget.FrameLayout.LayoutParams?((android.widget.FrameLayout.LayoutParams)layoutParams).topMargin:0;}public boolean isLayoutRequested(){return layoutPending;}public void invalidate(){if(!deferDraw&&ViewTreeObserver.draw!=null)ViewTreeObserver.draw.onDraw();}public ViewTreeObserver observer=new ViewTreeObserver();public ViewTreeObserver getViewTreeObserver(){return observer;}public void setVisibility(int v){visibility=v;}public int getWidth(){return width;}public int getHeight(){return height;}public void getLocationOnScreen(int[] p){if(parent!=null){parent.getLocationOnScreen(p);p[0]+=laidOutLeft;p[1]+=laidOutTop;}else{p[0]=screenX;p[1]=screenY;}}public ViewGroup getParent(){return parent;}public void setLayoutParams(Object p){layoutParams=p;layoutPending=true;}}''')
put('android/view/ViewTreeObserver.java','''package android.view;public class ViewTreeObserver {
 public interface OnWindowFocusChangeListener{void onWindowFocusChanged(boolean focused);}
 public interface OnPreDrawListener{boolean onPreDraw();}
 public interface OnDrawListener{void onDraw();}
 public static OnDrawListener draw;
 public void addOnDrawListener(OnDrawListener listener){draw=listener;}
 public void removeOnDrawListener(OnDrawListener listener){if(draw==listener)draw=null;}
 public OnWindowFocusChangeListener focus;
 public void addOnWindowFocusChangeListener(OnWindowFocusChangeListener listener){focus=listener;}
 public void removeOnWindowFocusChangeListener(OnWindowFocusChangeListener listener){}
 public OnPreDrawListener preDraw;
 public void addOnPreDrawListener(OnPreDrawListener listener){preDraw=listener;}
 public void removeOnPreDrawListener(OnPreDrawListener listener){}
 public boolean isAlive(){return true;}
}''')
put('android/view/ViewGroup.java','''package android.view;public class ViewGroup extends View {public void removeView(View v){v.parent=null;}public void addView(View v){v.parent=this;}}''')
put('android/view/Window.java','package android.view;public class Window {public View decor=new View();public View getDecorView(){return decor;}}')
put('android/view/Gravity.java','package android.view;public class Gravity {public static int CENTER=17;}')
put('android/widget/FrameLayout.java','''package android.widget;import android.view.*;import android.content.Context;public class FrameLayout extends ViewGroup {public FrameLayout(Context c){}public void addView(View v,LayoutParams p){super.addView(v);}public static class LayoutParams {public int leftMargin,topMargin,width,height;public LayoutParams(int w,int h){width=w;height=h;}public LayoutParams(int w,int h,int g){this(w,h);}}}''')
put('android/app/Activity.java','''package android.app;import android.content.Context;import android.widget.FrameLayout;public class Activity extends Context {public static int MODE_PRIVATE=0;public boolean focused=true;public boolean hasWindowFocus(){return focused;}public FrameLayout root=new FrameLayout(this);public android.view.Window window=new android.view.Window();public android.view.Window getWindow(){return window;}public void runOnUiThread(Runnable r){r.run();}public <T>T findViewById(int i){return (T)root;}}''')
put('com/getcapacitor/JSObject.java','''package com.getcapacitor;import java.util.*;public class JSObject extends HashMap<String,Object>{public Object opt(String k){return get(k);}public String optString(String k,String d){return String.valueOf(getOrDefault(k,d));}public JSObject put(String k,Object v){super.put(k,v);return this;}}''')
put('com/getcapacitor/PluginCall.java','''package com.getcapacitor;public class PluginCall {public JSObject args=new JSObject(),result;public PluginCall(){}public PluginCall(JSObject a){args=a;}public JSObject getData(){return args;}public String getString(String k,String d){return (String)args.getOrDefault(k,d);}public Float getFloat(String k,Float d){return ((Number)args.getOrDefault(k,d)).floatValue();}public Boolean getBoolean(String k,boolean d){return (Boolean)args.getOrDefault(k,d);}public JSObject getObject(String k,JSObject d){return (JSObject)args.getOrDefault(k,d);}public void resolve(){result=new JSObject();}public void resolve(JSObject o){result=o;}public void reject(String m){throw new RuntimeException(m);}public void reject(String m,String code){throw new RuntimeException(code);}}''')
put('com/getcapacitor/PluginMethod.java','package com.getcapacitor;public @interface PluginMethod{}')
put('com/getcapacitor/annotation/CapacitorPlugin.java','package com.getcapacitor.annotation;public @interface CapacitorPlugin {String name();}')
put('com/getcapacitor/Bridge.java','''package com.getcapacitor;import android.view.View;public class Bridge{public View web=new View();public View getWebView(){return web;}}''')
put('com/getcapacitor/Plugin.java','''package com.getcapacitor;import android.app.Activity;import android.content.*;import android.content.res.Configuration;import java.util.*;public class Plugin {public Activity activity=new Activity();public Bridge bridge=new Bridge();public List<JSObject> events=new ArrayList<>();public Context getContext(){return activity;}public Activity getActivity(){return activity;}public Bridge getBridge(){return bridge;}public void load(){}public void notifyListeners(String n,JSObject o,boolean retain){if(!n.equals("rewardedState"))events.add(o);}protected void handleOnConfigurationChanged(Configuration c){}protected void handleOnPause(){}protected void handleOnResume(){}protected void handleOnDestroy(){}}''')
put('io/appmetrica/analytics/AppMetrica.java','package io.appmetrica.analytics;public class AppMetrica{public static void reportEvent(String n,String s){}}')
put('com/seedsbits/game/preview/R.java','''package com.seedsbits.game.preview;public class R{public static class string {public static int appmetrica_api_key=1,yandex_banner_id=2,yandex_rewarded_id=3,yandex_interstitial_id=4,analytics_channel=6,artifact_channel=7;}public static class bool{public static int ads_test_mode=5;}}''')
base='com/yandex/mobile/ads/'
for c in ['AdError','AdRequestError','ImpressionData']:
 put(base+'common/'+c+'.java',f'package com.yandex.mobile.ads.common;public class {c}{{}}')
put(base+'common/AdRequest.java','''package com.yandex.mobile.ads.common;public class AdRequest {public static class Builder{public Builder(String id){}public AdRequest build(){return new AdRequest();}}}''')
put(base+'common/YandexAds.java','''package com.yandex.mobile.ads.common;import android.content.Context;public class YandexAds {public static Runnable pending;public static void initialize(Context c,Runnable r){pending=r;}public static void ready(){pending.run();}}''')
for kind in ['Interstitial','Rewarded']:
 pkg=kind.lower();extra='void onRewarded(Reward reward);'if kind=='Rewarded'else''
 put(base+pkg+'/'+kind+'AdEventListener.java',f'''package com.yandex.mobile.ads.{pkg};import com.yandex.mobile.ads.common.*;public interface {kind}AdEventListener{{void onAdShown();void onAdDismissed();void onAdFailedToShow(AdError e);void onAdClicked();void onAdImpression(ImpressionData d);{extra}}}''')
 put(base+pkg+'/'+kind+'AdLoadListener.java',f'''package com.yandex.mobile.ads.{pkg};import com.yandex.mobile.ads.common.*;public interface {kind}AdLoadListener{{void onAdLoaded({kind}Ad a);void onAdFailedToLoad(AdRequestError e);}}''')
 put(base+pkg+'/'+kind+'AdLoader.java',f'''package com.yandex.mobile.ads.{pkg};import com.yandex.mobile.ads.common.*;import android.content.Context;public class {kind}AdLoader{{public static {kind}AdLoader last;public {kind}AdLoadListener listener;public int requests;public {kind}AdLoader(Context c){{last=this;}}public void loadAd(AdRequest a,{kind}AdLoadListener l){{listener=l;requests++;}}}}''')
 put(base+pkg+'/'+kind+'Ad.java',f'''package com.yandex.mobile.ads.{pkg};import android.app.Activity;public class {kind}Ad{{public {kind}AdEventListener listener;public int shows;public void setAdEventListener({kind}AdEventListener l){{listener=l;}}public void show(Activity a){{shows++;}}}}''')
put(base+'rewarded/Reward.java','package com.yandex.mobile.ads.rewarded;public class Reward{}')
put(base+'banner/BannerAdSize.java','''package com.yandex.mobile.ads.banner;import android.content.Context;public class BannerAdSize {public static int testHeight=50,widthDp,maxHeightDp;public static BannerAdSize inline(Context c,int width,int maxHeight){widthDp=width;maxHeightDp=maxHeight;return new BannerAdSize();}public int getHeightInPixels(Context c){return Math.round(testHeight*c.getResources().getDisplayMetrics().density);}}''')
put(base+'banner/BannerAdEventListener.java','''package com.yandex.mobile.ads.banner;import com.yandex.mobile.ads.common.*;public interface BannerAdEventListener {void onAdLoaded();void onAdFailedToLoad(AdRequestError e);void onAdClicked();void onImpression(ImpressionData i);}''')
put(base+'banner/BannerAdView.java','''package com.yandex.mobile.ads.banner;import android.view.View;import android.content.Context;import com.yandex.mobile.ads.common.*;import java.util.*;public class BannerAdView extends View{public static List<BannerAdView> all=new ArrayList<>();public BannerAdEventListener listener;public boolean destroyed;public int requests;public BannerAdView(Context c){all.add(this);}public void setAdSize(BannerAdSize s){}public void setBannerAdEventListener(BannerAdEventListener l){listener=l;}public void destroy(){destroyed=true;}public void loadAd(AdRequest r){requests++;}}''')
put('com/seedsbits/game/preview/SeedsDailyReminder.java','package com.seedsbits.game.preview;public class SeedsDailyReminder{public static boolean fail;public static void sync(android.content.Context c){if(fail)throw new RuntimeException();}}')
put('com/seedsbits/game/preview/SeedsAdRevenue.java','package com.seedsbits.game.preview;final class SeedsAdRevenue{static void report(android.content.Context c,String kind,com.yandex.mobile.ads.common.ImpressionData d){}static void report(android.content.Context c,String k,com.yandex.mobile.ads.common.ImpressionData d,String i,String s){}}')
put('com/seedsbits/game/preview/SeedsApplication.java','package com.seedsbits.game.preview;public class SeedsApplication {public static int calls;static void report(android.content.Context c,String n,com.getcapacitor.JSObject d){calls++;}}')
put('org/json/JSONArray.java','''package org.json;import java.util.*;public class JSONArray {List<String> items=new ArrayList<>();public JSONArray(){}public JSONArray(String s){String body=s.substring(1,s.length()-1);if(!body.isEmpty())for(String x:body.split(","))items.add(x.substring(1,x.length()-1));}public int length(){return items.size();}public String optString(int i){return items.get(i);}public JSONArray put(String s){items.add(s);return this;}public JSONArray put(Object s){items.add(String.valueOf(s));return this;}public String toString(){List<String> quoted=new ArrayList<>();for(String s:items)quoted.add(((char)34)+s+((char)34));return "["+String.join(",",quoted)+"]";}}''')
put('org/json/JSONObject.java','''package org.json;public class JSONObject {
 private final String data;
 public JSONObject(String data){this.data=data;}
 public String getString(String key){
  String prefix=key+"=";
  for(String field:data.substring(1,data.length()-1).split(", ")) {
   if(field.startsWith(prefix))return field.substring(prefix.length());
  }
  throw new IllegalArgumentException(key);
 }
}''')
for name in ('SeedsMonetizationPlugin', 'SeedsInstallStore'):
 shutil.copyfile(f'native/android/{name}.java',root/f'src/com/seedsbits/game/preview/{name}.java')
for name in ['Preferences','PreferencesConfiguration']:
 put(f'com/capacitorjs/plugins/preferences/{name}.java',Path(f'node_modules/@capacitor/preferences/android/src/main/java/com/capacitorjs/plugins/preferences/{name}.java').read_text())
put('com/capacitorjs/plugins/preferences/Probe.java','package com.capacitorjs.plugins.preferences;import android.content.Context;public class Probe{public static void write(Context c,String k,String v){new Preferences(c,PreferencesConfiguration.DEFAULTS).set(k,v);}}')

put('com/seedsbits/game/preview/AuditHarness.java','''package com.seedsbits.game.preview;
import com.getcapacitor.*;import com.yandex.mobile.ads.common.*;import com.yandex.mobile.ads.rewarded.*;import com.yandex.mobile.ads.interstitial.*;import com.yandex.mobile.ads.banner.*;import android.content.res.Configuration;import android.os.*;
public class AuditHarness {
 static SeedsMonetizationPlugin fresh(boolean ready){Handler.tasks.clear();BannerAdView.all.clear();android.content.res.Resources.density=1;SeedsMonetizationPlugin p=new SeedsMonetizationPlugin();p.load();if(ready)YandexAds.ready();return p;}
 static PluginCall request(String k){return new PluginCall(new JSObject().put("kind",k).put("attempt","native-audit"));}
 static long revision; static PluginCall box(){return new PluginCall(new JSObject().put("visible",true).put("revision",++revision).put("viewportWidth",390).put("viewportHeight",844).put("x",16).put("y",750).put("width",358).put("height",72));}
 static void check(String name,boolean pass,String detail){System.out.printf("%s|%s|%s%n",name,pass,detail);}
 public static void main(String[]x)throws Exception{
  SeedsMonetizationPlugin p=fresh(true);RewardedAd a=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(a);p.show(request("rewarded"));a.listener.onAdShown();a.listener.onRewarded(new Reward());String first=(String)p.events.get(0).get("token");p.acknowledge(new PluginCall(new JSObject().put("token",first)));a.listener.onRewarded(new Reward());check("N01_duplicate_reward_after_ack",p.events.size()==1,"native receipts="+p.events.size());
  p=fresh(false);p.banner(box());YandexAds.ready();check("N02_delayed_sdk_banner",BannerAdView.all.size()>0,"banner requests after SDK ready="+BannerAdView.all.size());
  p=fresh(true);p.banner(box());BannerAdView old=BannerAdView.all.get(0);BannerAdEventListener late=old.listener;p.handleOnConfigurationChanged(new Configuration());PluginCall resized=box();resized.args.put("width",320);p.banner(resized);BannerAdView next=BannerAdView.all.get(1);late.onAdFailedToLoad(new AdRequestError());check("N03_stale_banner_callback",!next.destroyed,"replacement destroyed="+next.destroyed);
  p=fresh(true);a=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(a);PluginCall pending=request("rewarded");p.show(pending);Handler.fire();check("N04_missing_preshow_callback",pending.result!=null,"deadline released call="+(pending.result!=null));
  p=fresh(true);int count=RewardedAdLoader.last.requests;RewardedAdLoader.last.listener.onAdFailedToLoad(new AdRequestError());p.preload(new PluginCall());check("N05_no_immediate_retry",RewardedAdLoader.last.requests==count,"requests="+RewardedAdLoader.last.requests);SystemClock.now+=60001;p.preload(new PluginCall());check("N06_retry_after_interval",RewardedAdLoader.last.requests==count+1,"requests="+RewardedAdLoader.last.requests);
  p=fresh(true);InterstitialAd i=new InterstitialAd();InterstitialAdLoader.last.listener.onAdLoaded(i);PluginCall recent=request("interstitial");p.show(recent);check("N07_initial_grace",i.shows==0,"shows="+i.shows);p.activity.prefs.edit().putLong("last_fullscreen",System.currentTimeMillis()-181000).commit();p.show(request("interstitial"));check("N08_interval_eligible",i.shows==1,"shows="+i.shows);i.listener.onAdShown();i.listener.onAdDismissed();InterstitialAd nextI=new InterstitialAd();InterstitialAdLoader.last.listener.onAdLoaded(nextI);p.show(request("interstitial"));check("N09_interval_persisted",nextI.shows==0,"shows="+nextI.shows);
  p=fresh(true);a=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(a);pending=request("rewarded");p.show(pending);p.handleOnDestroy();check("N10_destroy_unblocks",pending.result!=null,"resolved="+(pending.result!=null));
  p=fresh(true);a=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(a);p.show(request("rewarded"));a.listener.onAdShown();a.listener.onRewarded(new Reward());String token=(String)p.events.get(0).get("token");android.content.SharedPreferences game=p.activity.getSharedPreferences("CapacitorStorage",0);game.fail=true;boolean rejected=false;try { p.persistState(new PluginCall(new JSObject().put("key","seeds-bits.progress.v2").put("value","bonus=3").put("settingsKey","seeds-bits.settings.v1").put("settings","{}"))); p.acknowledge(new PluginCall(new JSObject().put("token",token))); } catch (RuntimeException failure) { rejected=true; }boolean retained=p.activity.prefs.durable.containsKey("reward_token");check("N11_durable_save_failure",retained && rejected,"volatileGame="+game.data.containsKey("progress")+",durableGame="+game.durable.containsKey("progress")+",nativePending="+retained);
  p=fresh(true);p.activity.prefs.edit().putLong("last_fullscreen",System.currentTimeMillis()-181000).commit();a=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(a);p.show(request("rewarded"));a.listener.onAdShown();a.listener.onAdDismissed();i=new InterstitialAd();InterstitialAdLoader.last.listener.onAdLoaded(i);p.show(request("interstitial"));check("N12_reward_delays_interstitial",i.shows==0,"shows="+i.shows);
  p=fresh(true);PluginCall saved=new PluginCall(new JSObject().put("key","seeds-bits.progress.v2").put("value","saved-game").put("settingsKey","seeds-bits.settings.v1").put("settings","saved-settings"));p.persistState(saved);game=p.activity.getSharedPreferences("CapacitorStorage",0);check("N13_durable_both_keys",saved.result!=null && "saved-game".equals(game.durable.get("seeds-bits.progress.v2")) && "saved-settings".equals(game.durable.get("seeds-bits.settings.v1")),"both keys committed");
  p=fresh(true);p.activity.prefs.edit().putString("reward_token","earned").putString("reward_attempt","native-audit").commit();p.activity.prefs.fail=true;boolean ackRejected=false;try{p.acknowledge(new PluginCall(new JSObject().put("token","earned")));}catch(RuntimeException failure){ackRejected=true;}check("N14_ack_failure_reported",ackRejected && p.activity.prefs.durable.containsKey("reward_token"),"ack rejected="+ackRejected);
  p=fresh(true);a=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(a);p.show(request("rewarded"));RewardedAdEventListener stale=a.listener;a.listener.onAdShown();a.listener.onRewarded(new Reward());p.acknowledge(new PluginCall(new JSObject().put("token",p.events.get(0).get("token"))));a.listener.onAdDismissed();RewardedAd replacement=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(replacement);PluginCall replacementCall=request("rewarded");p.show(replacementCall);stale.onAdDismissed();stale.onRewarded(new Reward());check("N15_stale_fullscreen_callback",replacementCall.result==null && p.events.size()==1,"replacement open, receipts="+p.events.size());
  p=fresh(false);p.banner(box());PluginCall hidden=box();hidden.args.put("visible",false);p.banner(hidden);YandexAds.ready();check("N16_sdk_ready_respects_hidden",BannerAdView.all.isEmpty(),"banners="+BannerAdView.all.size());
  p=fresh(true);BannerAdSize.testHeight=90;p.banner(box());check("N17_sdk_height_before_request",BannerAdView.all.isEmpty() && Integer.valueOf(90).equals(p.events.get(0).get("height")),"no request until 90px reserved");PluginCall taller=box();taller.args.put("height",90);p.banner(taller);check("N18_reserved_sdk_height_loads",BannerAdView.all.size()==1 && BannerAdView.all.get(0).requests==1,"banner loaded into resized shelf");BannerAdSize.testHeight=50;p.handleOnConfigurationChanged(new Configuration());resized=box();resized.args.put("width",320);p.banner(resized);check("N19_rotation_recalculates_height",Integer.valueOf(50).equals(p.events.get(p.events.size()-1).get("height")),"new orientation reports its own size");

  p=fresh(true);a=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(a);p.show(request("rewarded"));check("N20_fullscreen_suppresses_reminder",SeedsMonetizationPlugin.fullscreenActive,"fullscreen flag set before SDK callbacks");a.listener.onAdShown();a.listener.onAdDismissed();check("N21_dismiss_releases_reminder",!SeedsMonetizationPlugin.fullscreenActive,"fullscreen flag released after dismissal");

  p=fresh(true);SeedsDailyReminder.fail=true;PluginCall reminderWrite=new PluginCall(new JSObject().put("key","seeds-bits.progress.v2").put("value","committed").put("settingsKey","seeds-bits.settings.v1").put("settings","{}"));p.persistState(reminderWrite);SeedsDailyReminder.fail=false;check("N22_reminder_failure_after_commit",reminderWrite.result!=null && "committed".equals(p.activity.getSharedPreferences("CapacitorStorage",0).durable.get("seeds-bits.progress.v2")),"game remains durable and acknowledged");
  p=fresh(true);SeedsApplication.calls=0;PluginCall eventCall=new PluginCall(new JSObject().put("name","game_complete").put("data",new JSObject().put("event_id","stable-audit-id")));p.report(eventCall);p.report(eventCall);int beforeCalls=SeedsApplication.calls;p.activity.prefs.data.clear();p.activity.prefs.data.putAll(p.activity.prefs.durable);p.report(eventCall);check("N23_event_receipt_dedup",beforeCalls==1 && SeedsApplication.calls==1 && Boolean.TRUE.equals(eventCall.result.get("accepted")),"one SDK enqueue across repeat and disk restore");
  p=fresh(true);SeedsApplication.calls=0;p.activity.prefs.fail=true;boolean receiptRejected=false;try{p.report(new PluginCall(new JSObject().put("name","game_complete").put("data",new JSObject().put("event_id","receipt-fault"))));}catch(RuntimeException expected){receiptRejected=true;}check("N24_event_receipt_failure",receiptRejected && SeedsApplication.calls==1,"journal remains pending; SDK crash gap requires event_id dedup");

  p=fresh(true);p.banner(box());check("N25_compact_ad_request",BannerAdSize.maxHeightDp==50 && BannerAdSize.widthDp==358,"SDK receives available width and a 50dp height cap");
  p=fresh(true);android.content.res.Resources.density=3;p.bridge.web.width=975;p.bridge.web.height=2110;p.activity.root.width=1170;p.activity.root.height=2600;p.banner(box());android.widget.FrameLayout host=(android.widget.FrameLayout)BannerAdView.all.get(0).getParent();android.widget.FrameLayout.LayoutParams geometry=(android.widget.FrameLayout.LayoutParams)host.layoutParams;check("N26_density_and_webview_scale",Integer.valueOf(60).equals(p.events.get(0).get("height")) && geometry.height==150 && geometry.topMargin+geometry.height==2055,"50dp maps to 60 CSS px, stays bottom-aligned without stretching");
  PluginCall small=box();small.args.put("height",40);p.banner(small);check("N27_small_slot_never_clips",host.visibility==android.view.View.GONE,"wait for sufficient reserved height instead of cropping");p.banner(box());check("N28_resized_slot_restores_view",host.visibility==android.view.View.VISIBLE && BannerAdView.all.size()==1,"existing creative restored without another request");
  PluginCall narrower=box();narrower.args.put("width",320);p.banner(narrower);check("N29_width_change_rebuilds",BannerAdView.all.size()==2 && BannerAdSize.maxHeightDp==50,"real resize is not delayed by failed-load backoff");
  p=fresh(true);p.banner(box());BannerAdView failed=BannerAdView.all.get(0);failed.listener.onAdFailedToLoad(new AdRequestError());p.banner(box());boolean quiet=BannerAdView.all.size()==1;SystemClock.now+=60001;p.banner(box());check("N30_banner_failure_backoff",quiet && BannerAdView.all.size()==2,"failed load still retries only after the interval");
  p=fresh(true);PluginCall stalePlacement=box();p.banner(box());BannerAdView retainedView=BannerAdView.all.get(0);
  p.banner(stalePlacement);p.banner(box());check("N31_stale_revision_and_internal_route",BannerAdView.all.size()==1 && !retainedView.destroyed,"one view across identical and stale measurements");
  PluginCall hide=box();hide.args.put("visible",false);p.banner(hide);
  check("N32_guarded_reserve",retainedView.getParent().visibility==android.view.View.GONE,"real modal hides the retained view");
  p.banner(box());check("N33_banner_reveal_reuses_request",retainedView.getParent().visibility==android.view.View.VISIBLE && retainedView.requests==1,"same view and request restored");



  p=fresh(true);a=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(a);PluginCall magnetic=request("rewarded");magnetic.args.put("product","magnet_1").put("intent_id","magnet-intent").put("offer_id","magnet-offer").put("ad_session_id","magnet-session");p.show(magnetic);magnetic.args.put("product","hint_pack_3");a.listener.onAdShown();a.listener.onRewarded(new Reward());JSObject frozen=p.events.get(0);check("N31_frozen_product", "magnet_1".equals(frozen.get("product")) && "magnet-intent".equals(frozen.get("intent_id")) && Integer.valueOf(1).equals(frozen.get("version")),"immutable product and intent despite request mutation");
  p.activity.prefs.fail=true;boolean failedAck=false;try{p.acknowledge(new PluginCall(new JSObject().put("token",frozen.get("token"))));}catch(RuntimeException e){failedAck=true;}a.listener.onAdDismissed();RewardedAd afterAck=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(afterAck);p.show(request("rewarded"));check("N32_failed_ack_blocks_overwrite",failedAck && afterAck.shows==0,"failed removal retains earned receipt independently of prefs memory");p.activity.prefs.fail=false;PluginCall recoveredReceipt=new PluginCall();p.pending(recoveredReceipt);check("N33_ack_retry_recovers_receipt",recoveredReceipt.result.get("reward")!=null,"same pending product restored before retry");
  p=fresh(true);PluginCall state=new PluginCall();p.readiness(state);check("N34_loading_readiness","loading".equals(state.result.get("state")),"native loading snapshot");a=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(a);state=new PluginCall();p.readiness(state);boolean ready="ready".equals(state.result.get("state"));p.handleOnPause();state=new PluginCall();p.readiness(state);check("N35_lifecycle_readiness",ready && "background".equals(state.result.get("reason")),"loaded object is not ready in background");
  p=fresh(true);SeedsApplication.calls=0;PluginCall unknown=new PluginCall(new JSObject().put("name","not_allowed"));p.report(unknown);PluginCall allowed=new PluginCall(new JSObject().put("name","assist_apply").put("data",new JSObject().put("event_id","assist-native")));p.report(allowed);p.report(allowed);check("N36_real_dispatch_allowlist",Boolean.FALSE.equals(unknown.result.get("accepted")) && Boolean.TRUE.equals(allowed.result.get("accepted")) && SeedsApplication.calls==1,"new assist dispatches exactly once; unknown name rejected");
  p=fresh(true);a=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(a);PluginCall diskFailure=request("rewarded");p.show(diskFailure);a.listener.onAdShown();p.activity.prefs.fail=true;a.listener.onRewarded(new Reward());boolean noPrematureGrant=p.events.isEmpty();a.listener.onAdDismissed();p.activity.prefs.fail=false;PluginCall retryPending=new PluginCall();p.pending(retryPending);check("N37_native_reward_commit_retry",noPrematureGrant && retryPending.result.get("reward")!=null,"failed native disk commit does not emit reward; retry preserves same earned token");
  p=fresh(true);p.activity.prefs.edit().putString("reward_token","future").putString("reward_attempt","old").putString("reward_version","9").putString("reward_product","unknown").commit();PluginCall future=new PluginCall();p.pending(future);JSObject unknownReceipt=(JSObject)future.result.get("reward");check("N38_future_receipt_preserved",Integer.valueOf(9).equals(unknownReceipt.get("version")) && "unknown".equals(unknownReceipt.get("product")),"native does not reinterpret future product as hints");


  p=fresh(true);Handler.fire();state=new PluginCall();p.readiness(state);check("N39_load_wait_is_bounded","unavailable".equals(state.result.get("state")) && "load_timeout".equals(state.result.get("reason")),"UI stops waiting without another SDK load");
  a=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(a);state=new PluginCall();p.readiness(state);check("N40_late_loaded_never_autoshows","ready".equals(state.result.get("state")) && a.shows==0,"late loaded only enables a future explicit tap");

  p=fresh(true);SeedsApplication.calls=0;PluginCall route=new PluginCall(new JSObject().put("name","result_transition").put("data",new JSObject().put("event_id","result-route")));p.report(route);check("N41_result_route_native_dispatch",Boolean.TRUE.equals(route.result.get("accepted")) && SeedsApplication.calls==1,"result transition reaches actual native allowlist");

  // A real fullscreen is not released on host focus; delayed earned is still authoritative.
  p=fresh(true);a=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(a);PluginCall focusedReward=request("rewarded");
  p.show(focusedReward);a.listener.onAdShown();p.bridge.web.observer.focus.onWindowFocusChanged(false);p.bridge.web.observer.focus.onWindowFocusChanged(true);Handler.fire();
  check("N43_focus_does_not_dismiss_rewarded",focusedReward.result==null && SeedsMonetizationPlugin.fullscreenActive && p.events.isEmpty(),"no reward is granted for regaining focus");
  a.listener.onRewarded(new Reward());a.listener.onRewarded(new Reward());
  check("N44_missing_dismiss_delayed_earned",p.events.size()==1 && p.activity.prefs.durable.containsKey("reward_token") && focusedReward.result==null,"late ordinary credit is durable even while the fullscreen remains active");
  a.listener.onAdDismissed();a.listener.onAdDismissed();
  check("N45_sdk_dismiss_releases",focusedReward.result!=null && !SeedsMonetizationPlugin.fullscreenActive,"only SDK dismissal releases gameplay");

  p=fresh(true);a=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(a);
  PluginCall earlier=request("rewarded");earlier.args.put("ad_session_id","earlier");p.show(earlier);a.listener.onAdShown();a.listener.onAdDismissed();
  RewardedAd later=new RewardedAd();RewardedAdLoader.last.listener.onAdLoaded(later);
  PluginCall laterCall=request("rewarded");laterCall.args.put("ad_session_id","later");p.show(laterCall);later.listener.onAdShown();later.listener.onRewarded(new Reward());
  a.listener.onRewarded(new Reward());a.listener.onAdDismissed();a.listener.onRewarded(new Reward());
  check("N46_late_old_claim_queued",laterCall.result==null && p.events.size()==1 && p.activity.prefs.durable.containsKey("reward_tail_1_token"),"older earned is preserved without touching a newer fullscreen");
  SeedsMonetizationPlugin recreated=new SeedsMonetizationPlugin();recreated.activity.prefs.durable.putAll(p.activity.prefs.durable);
  recreated.activity.prefs.data.putAll(p.activity.prefs.durable);recreated.load();
  PluginCall nextReceipt=new PluginCall();recreated.pending(nextReceipt);
  JSObject recoveredHead=(JSObject)nextReceipt.result.get("reward");
  recreated.acknowledge(new PluginCall(new JSObject().put("token",recoveredHead.get("token"))));
  nextReceipt=new PluginCall();recreated.pending(nextReceipt);
  check("N47_restart_keeps_both_claims","later".equals(recoveredHead.get("ad_session_id")) && "earlier".equals(((JSObject)nextReceipt.result.get("reward")).get("ad_session_id")),"both receipts recovered exactly in order across recreation");

  p=fresh(true);p.activity.prefs.edit().putLong("last_fullscreen",System.currentTimeMillis()-181000).commit();
  i=new InterstitialAd();InterstitialAdLoader.last.listener.onAdLoaded(i);PluginCall focusedInter=request("interstitial");p.show(focusedInter);i.listener.onAdShown();
  p.bridge.web.observer.focus.onWindowFocusChanged(false);p.bridge.web.observer.focus.onWindowFocusChanged(true);Handler.fire();
  check("N48_interstitial_focus_does_not_dismiss",focusedInter.result==null && SeedsMonetizationPlugin.fullscreenActive,"returning focus never releases the overlay");
  i.listener.onAdDismissed();

  p=fresh(true);p.banner(box());BannerAdView firstView=BannerAdView.all.get(0);
  p.handleOnConfigurationChanged(new Configuration());p.banner(box());
  check("N49_same_geometry_config",BannerAdView.all.size()==1 && firstView.requests==1,"same placement survives configuration event");
  PluginCall configOne=new PluginCall();p.initialize(configOne);PluginCall placementOne=box();placementOne.args.put("epoch",configOne.result.get("bannerEpoch")).put("revision",20);p.banner(placementOne);
  PluginCall configTwo=new PluginCall();p.initialize(configTwo);PluginCall placementTwo=box();placementTwo.args.put("epoch",configTwo.result.get("bannerEpoch")).put("revision",1);p.banner(placementTwo);
  placementOne.args.put("visible",false).put("revision",21);p.banner(placementOne);
  check("N50_webview_epoch_handoff",firstView.getParent().visibility==android.view.View.VISIBLE && firstView.requests==1,"revision 1 of new WebView accepted; old hidden geometry rejected");
  p.bannerExpectation(new PluginCall(new JSObject().put("visible",true)));
  placementTwo.args.put("visible",false).put("revision",2);p.banner(placementTwo);p.bridge.web.observer.preDraw.onPreDraw();
  PluginCall hiddenSample=new PluginCall();p.bannerDiagnostics(hiddenSample);
  check("N51_expected_frame_counts_js_hide",Integer.valueOf(1).equals(hiddenSample.result.get("hiddenFrames")),"JS visibility cannot remove a frame from the expected denominator");

  p=fresh(true);android.content.res.Resources.density=2;
  p.bridge.web.width=p.activity.root.width=640;p.bridge.web.height=p.activity.root.height=1136;
  PluginCall smallViewport=box();smallViewport.args.put("viewportWidth",320).put("viewportHeight",568).put("width",288).put("y",514).put("height",50).put("pixelRatio",2);
  p.banner(smallViewport);BannerAdView beforeResize=BannerAdView.all.get(0);
  p.bridge.web.width=p.activity.root.width=720;p.bridge.web.height=p.activity.root.height=1296;
  smallViewport.args.put("revision",++revision);p.banner(smallViewport);
  boolean preserved=BannerAdView.all.size()==1 && !beforeResize.destroyed && beforeResize.getParent().visibility==android.view.View.GONE;
  PluginCall wideViewport=box();wideViewport.args.put("viewportWidth",360).put("viewportHeight",648).put("width",328).put("y",594).put("height",50).put("pixelRatio",2);
  p.banner(wideViewport);
  check("N52_resize_waits_for_matching_viewport",preserved && BannerAdView.all.size()==2 && beforeResize.destroyed && BannerAdView.all.get(1).requests==1,"one replacement after the native and CSS widths agree");

  p=fresh(true);android.content.res.Resources.density=2;
  p.bridge.web.width=p.activity.root.width=640;p.bridge.web.height=p.activity.root.height=1136;
  p.activity.window.decor.width=640;p.activity.window.decor.height=1232;p.activity.root.screenY=p.bridge.web.screenY=48;
  PluginCall fixedSlot=box();fixedSlot.args.put("viewportWidth",320).put("viewportHeight",568).put("width",288).put("y",514).put("height",50).put("pixelRatio",2);
  p.banner(fixedSlot);BannerAdView retainedInset=BannerAdView.all.get(0);
  p.bannerExpectation(new PluginCall(new JSObject().put("visible",true)));
  int fixedTop=p.activity.root.screenY+((android.widget.FrameLayout.LayoutParams)retainedInset.getParent().layoutParams).topMargin;
  p.activity.root.height=p.bridge.web.height=1232;p.activity.root.screenY=p.bridge.web.screenY=0;fixedSlot.args.put("revision",++revision);p.banner(fixedSlot);p.bridge.web.observer.preDraw.onPreDraw();
  boolean insetRetained=retainedInset.getParent().visibility==android.view.View.VISIBLE && p.activity.root.screenY+((android.widget.FrameLayout.LayoutParams)retainedInset.getParent().layoutParams).topMargin==fixedTop;
  p.activity.root.height=p.bridge.web.height=1136;p.activity.root.screenY=p.bridge.web.screenY=48;fixedSlot.args.put("revision",++revision);p.banner(fixedSlot);p.bridge.web.observer.preDraw.onPreDraw();
  PluginCall insetSample=new PluginCall();p.bannerDiagnostics(insetSample);
  check("N53_insets_bounce_retains_slot",insetRetained && BannerAdView.all.size()==1 && retainedInset.requests==1 && Integer.valueOf(0).equals(insetSample.result.get("hiddenFrames")),"transient WebView height cannot move or hide a validated same-window banner");
  p.activity.focused=false;p.bridge.web.observer.focus.onWindowFocusChanged(false);
  check("N54_insets_hold_never_overrides_background",retainedInset.getParent().visibility==android.view.View.GONE,"a retained slot still hides immediately when the Activity loses focus");
  p.activity.focused=true;fixedSlot.args.put("revision",++revision);p.banner(fixedSlot);
  boolean visibleBeforeHeightResize=retainedInset.getParent().visibility==android.view.View.VISIBLE;
  p.activity.window.decor.height=1392;p.activity.root.height=p.bridge.web.height=1296;fixedSlot.args.put("revision",++revision);p.banner(fixedSlot);
  check("N55_real_window_height_resize_hides",visibleBeforeHeightResize && retainedInset.getParent().visibility==android.view.View.GONE,"retention never carries a creative through a real physical window resize");

  p=fresh(true);p.banner(box());
  android.view.View hostForDraw=BannerAdView.all.get(0).getParent();
  hostForDraw.laidOutTop=1000;p.activity.root.screenY=48;
  android.view.View.deferDraw=true;PluginCall drawSample=new PluginCall();p.bannerDiagnostics(drawSample);
  boolean pendingDiagnostic=drawSample.result==null;
  hostForDraw.laidOutTop=952;hostForDraw.layoutPending=false;p.bridge.web.observer.preDraw.onPreDraw();
  android.view.ViewTreeObserver.draw.onDraw();android.view.View.deferDraw=false;
  JSObject requestSample=(JSObject)drawSample.result.get("atRequest");
  check("N56_diagnostics_wait_for_draw",pendingDiagnostic && "draw".equals(drawSample.result.get("phase")) &&
    Integer.valueOf(1048).equals(requestSample.get("screenTop")) && Integer.valueOf(1000).equals(drawSample.result.get("screenTop")) &&
    Boolean.TRUE.equals(requestSample.get("hostLayoutPending")) && Boolean.FALSE.equals(drawSample.result.get("hostLayoutPending")),
    "request sees old layout plus new origin; draw sample records only the rendered rectangle");
  p.bannerExpectation(new PluginCall(new JSObject().put("visible",true)));android.view.ViewTreeObserver.draw.onDraw();
  hostForDraw.laidOutTop++;android.view.ViewTreeObserver.draw.onDraw();
  PluginCall shiftedFrame=new PluginCall();p.bannerDiagnostics(shiftedFrame);
  check("N57_each_draw_checks_physical_continuity",((Number)shiftedFrame.result.get("movedFrames")).intValue()>0,
    "a real single-frame displacement is recorded even if endpoint screenshots match");

  p=fresh(true);p.banner(box());BannerAdView.all.get(0).listener.onAdLoaded();
  PluginCall bannerOnly=new PluginCall();p.bannerDiagnostics(bannerOnly);
  boolean bannerIsNotInterstitial=Boolean.FALSE.equals(bannerOnly.result.get("interstitialReady"));
  InterstitialAdLoader.last.listener.onAdLoaded(new InterstitialAd());
  PluginCall fullscreenLoaded=new PluginCall();p.bannerDiagnostics(fullscreenLoaded);
  check("N58_independent_fullscreen_readiness",bannerIsNotInterstitial && Boolean.TRUE.equals(fullscreenLoaded.result.get("interstitialReady")) &&
    Boolean.FALSE.equals(fullscreenLoaded.result.get("rewardedReady")) && fullscreenLoaded.result.containsKey("nativeMs") && !fullscreenLoaded.result.containsKey("ms"),
    "banner load never stands in for a fullscreen load; native timestamps cannot overwrite the recorder clock");

  p=fresh(true);PluginCall lab=new PluginCall(new JSObject().put("key","seeds-bits.lab.trials.v1").put("value","lab-only"));p.persistLabState(lab);game=p.activity.getSharedPreferences("CapacitorStorage",0);boolean isolated=lab.result!=null && "lab-only".equals(game.durable.get("seeds-bits.lab.trials.v1"));boolean invalidLab=false;try{p.persistLabState(new PluginCall(new JSObject().put("key","seeds-bits.progress.v2").put("value","bad")));}catch(RuntimeException failure){invalidLab=true;}check("N42_lab_storage_namespace",isolated&&invalidLab&&!game.data.containsKey("seeds-bits.progress.v2"),"lab method cannot write production progress");
  game.fail=true;boolean labFailure=false;try{p.persistLabState(new PluginCall(new JSObject().put("key","seeds-bits.lab.trials.v1").put("value","not-saved")));}catch(RuntimeException failure){labFailure=true;}check("N43_lab_storage_failure",labFailure && "lab-only".equals(game.durable.get("seeds-bits.lab.trials.v1")) && "lab-only".equals(game.data.get("seeds-bits.lab.trials.v1")),"failed lab commit retains previous authority");

  JSObject rustore=SeedsInstallStore.classify("ru.vk.store",null,"rustore");
  JSObject nashstore=SeedsInstallStore.classify(null,"com.nashstore","nashstore");
  JSObject conflict=SeedsInstallStore.classify("ru.vk.store","com.nashstore","rustore");
  check("N44_known_stores_and_conflict", "rustore".equals(rustore.get("install_store")) && "initiating_package".equals(rustore.get("store_evidence"))
   && "nashstore".equals(nashstore.get("install_store")) && "installer_package".equals(nashstore.get("store_evidence"))
   && "unknown".equals(conflict.get("install_store")) && "conflict".equals(conflict.get("store_evidence")), "production installer classifier");
  p=fresh(true);
  p.activity.packages.source.initiating="com.android.packageinstaller";
  PluginCall installation=new PluginCall();
  p.installContext(installation);
  check("N45_android_file_install_context", "unknown".equals(installation.result.get("install_store")) &&
   "rustore".equals(installation.result.get("artifact_channel")) && "fresh".equals(installation.result.get("acquisition_state")) &&
   "preview".equals(installation.result.get("build_channel")) && "es-MX".equals(((org.json.JSONArray)installation.result.get("locales")).optString(0)),
   "forwarded file preserves only the artifact channel");
  p.activity.packages.source.initiating="com.nashstore";
  SeedsEngagementPlugin.externalWindow=true;
  PluginCall reviewBlocked=request("interstitial");p.show(reviewBlocked);
  check("RV51_review_blocks_native_ad","unavailable".equals(reviewBlocked.result.get("status")),"no ad opportunity/cooldown change");
  SeedsEngagementPlugin.externalWindow=false;
  SeedsApplication.calls=0;
  boolean reviewDiagnosticsAccepted=true;
  for(String name:new String[]{"review_eligibility","review_prepare","review_request","review_flow"}) {
    PluginCall diagnostic=new PluginCall(new JSObject().put("name",name).put("data",new JSObject().put("status","sdk_error")));
    p.report(diagnostic);reviewDiagnosticsAccepted &= Boolean.TRUE.equals(diagnostic.result.get("accepted"));
  }
  check("RV51_diagnostics_native_dispatch",reviewDiagnosticsAccepted && SeedsApplication.calls==4,"all four review phases reach the actual native analytics dispatch");
  boolean falseClaimsRejected=true;
  for(String name:new String[]{"review_submitted","review_shown"}) {
    PluginCall falseClaim=new PluginCall(new JSObject().put("name",name));p.report(falseClaim);
    falseClaimsRejected &= Boolean.FALSE.equals(falseClaim.result.get("accepted"));
  }
  check("RV51_no_rating_or_impression_claim",falseClaimsRejected && SeedsApplication.calls==4,"completion cannot register an inferred rating or impression");
  SeedsApplication.calls=0;
  boolean addEventsAccepted=true;
  for(String name:new String[]{"classic_add_available","classic_add_prompt_shown","classic_add_success"}) {
    PluginCall event=new PluginCall(new JSObject().put("name",name).put("data",new JSObject().put("event_id","issue54-"+name).put("attempt","classic-test").put("episode","episode-test")));
    p.report(event);p.report(event);
    addEventsAccepted &= Boolean.TRUE.equals(event.result.get("accepted"));
  }
  check("ADD54_native_dispatch",addEventsAccepted && SeedsApplication.calls==3,"three exact events pass actual native allowlist and deduplicate event IDs");
  p.activity.packages.info.lastUpdateTime++;
  var cached=SeedsInstallStore.class.getDeclaredField("captured");
  cached.setAccessible(true);
  cached.set(null,null);
  PluginCall updated=new PluginCall();
  p.installContext(updated);
  check("N46_store_does_not_change_after_update","unknown".equals(updated.result.get("install_store")) &&
   "rustore".equals(updated.result.get("artifact_channel")), "app reloads the first capture after restart");

 }
}''')
files=[str(x)for x in (root/'src').rglob('*.java')]
c=subprocess.run([*(['javac'] if shutil.which('javac') else ['java','-m','jdk.compiler/com.sun.tools.javac.Main']),'-d',str(root/'classes'),*files],capture_output=True,text=True)
if c.returncode:print(c.stderr);raise SystemExit(c.returncode)
r=subprocess.run(['java','-cp',str(root/'classes'),'com.seedsbits.game.preview.AuditHarness'],capture_output=True,text=True)
if r.returncode:print(r.stderr);raise SystemExit(r.returncode)
Path('test-results/regression-061').mkdir(parents=True,exist_ok=True)
results=[dict(case=s.split('|')[0],passed=s.split('|')[1]=='true',detail=s.split('|')[2])for s in r.stdout.splitlines()];Path('test-results/regression-061/native-harness.json').write_text(json.dumps({'method':'unmodified production Java source compiled with deterministic SDK/Android doubles','results':results},indent=2));print(json.dumps(results,indent=2))

if not all(result["passed"] for result in results): raise SystemExit(1)
