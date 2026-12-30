// Issue54: isolated preview with real ADB taps and native bridge ACKs.
// Input/CDP/prefs helpers follow the already tested markets/android.mjs harness.
// No production QA hooks, analytics credentials or network calls.
import {execFileSync, spawn} from "node:child_process";
import fs from "node:fs";
import assert from "node:assert/strict";
import {createHash} from "node:crypto";
const app="com.seedsbits.game.preview", out="test-results/issue54-android";
fs.mkdirSync(out,{recursive:true});
const [candidate]=process.argv.slice(2);
const prefs=`/data/user/0/${app}/shared_prefs/CapacitorStorage.xml`;
const progress="seeds-bits.progress.v2", settings="seeds-bits.settings.v1";
const adb=(...args)=>execFileSync("adb",args,{encoding:"utf8",timeout:26000,maxBuffer:32e6}).trim();
const wait=ms=>new Promise(resolve=>setTimeout(resolve,ms));
const launch=()=>adb("shell","am","start","-W","-n",app+"/.MainActivity");
const stop=()=>adb("shell","am","force-stop",app);
function lockDeviceRotation(rotation) {
  adb("shell","wm","user-rotation","lock",String(rotation));
  assert.equal(adb("shell","settings","get","system","user_rotation"),String(rotation));
}
function launchOpeningInputCase() {
  assert.equal(adb("shell","pm","clear",app),"Success");
  // These cases measure native input/layout, with permission already granted.
  // The genuine first-result prompt/denial is a separate demo-SDK case.
  adb("shell","pm","grant",app,"android.permission.POST_NOTIFICATIONS");
  launch();
}
const shot=name=>fs.writeFileSync(`${out}/${name}.png`,execFileSync("adb",["exec-out","screencap","-p"]));
const decode=s=>s.replaceAll("&quot;",'"').replaceAll("&lt;","<").replaceAll("&gt;",">").replaceAll("&amp;","&");
const encode=s=>s.replaceAll("&","&amp;").replaceAll("<","&lt;").replaceAll(">","&gt;");
function profiles() {
  // Match SharedPreferencesImpl.loadFromDisk: an existing .bak wins even
  // when the primary XML is present but belongs to an interrupted write.
  const xml=adb("shell",`if [ -f ${prefs}.bak ]; then cat ${prefs}.bak 2>/dev/null || cat ${prefs}; else cat ${prefs} 2>/dev/null || cat ${prefs}.bak; fi`);
  return {xml,values:Object.fromEntries([...xml.matchAll(/<string name="([^"]+)">([\s\S]*?)<\/string>/g)].map(m=>[m[1],JSON.parse(decode(m[2]))]))};
}
async function expectSavedBoard(id, board) {
  // Undo renders before its Preferences write finishes. Check the disk state itself.
  let saved;
  for (let attempt=0;attempt<20;attempt++) {
    saved=profiles().values[progress].sessions[id]?.current.board;
    if (saved?.join("")===board.join("")) return;
    await wait(125);
  }
  assert.deepEqual(saved,board);
}
async function fixture(values) {
  stop();
  let xml=profiles().xml;
  for(const [key,data] of Object.entries(values)){
    const re=new RegExp(`<string name="${key.replaceAll(".","\\.")}">[\\s\\S]*?<\\/string>`);
    const el=`<string name="${key}">${encode(JSON.stringify(data))}</string>`;
    xml=re.test(xml)?xml.replace(re,()=>el):xml.replace("</map>",el+"\n</map>");
  }
  const file=`${out}/fixture.xml`;
  fs.writeFileSync(file,xml);
  adb("push",file,"/data/local/tmp/seeds-market.xml");
  adb("shell",`cat /data/local/tmp/seeds-market.xml > ${prefs}`);
  adb("shell","rm","-f",prefs+".bak");
  fs.unlinkSync(file);
}
async function connect() {
  let target;
  for(let i=0;i<70;i++){
    try{
      adb("forward","tcp:9223","localabstract:webview_devtools_remote_"+adb("shell","pidof",app));
      const targets=await (await fetch("http://127.0.0.1:9223/json/list")).json();
      // The ads SDK also creates debuggable WebViews in this process.
      target=targets.find(t=>t.type==="page" && /^https?:\/\/localhost(?:[/:?#]|$)/.test(t.url));
      if(target)break;
    }catch{}
    await wait(250);
  }
  assert(target,"No game debug WebView at the configured localhost origin");
  const ws=new WebSocket(target.webSocketDebuggerUrl), pending=new Map();let id=0;
  await new Promise((resolve,reject)=>{ws.onopen=resolve;ws.onerror=reject;});
  ws.onmessage=({data})=>{const resp=JSON.parse(data);pending.get(resp.id)?.(resp);
    if(resp.method==="Runtime.exceptionThrown" || resp.method==="Runtime.consoleAPICalled" && ["error","warning"].includes(resp.params?.type))
      fs.appendFileSync(out+"/webview-errors.jsonl",JSON.stringify(resp)+"\n");
  };
  ws.send(JSON.stringify({id:++id,method:"Runtime.enable"}));
  const evaluate=async expression=>{
    const seq=++id;
    const promise=new Promise((resolve,reject)=>{
      const timer=setTimeout(()=>{pending.delete(seq);reject(Error("CDP timeout: "+expression.slice(0,150)));},12000);
      pending.set(seq,response=>{clearTimeout(timer);pending.delete(seq);resolve(response);});
    });
    ws.send(JSON.stringify({id:seq,method:"Runtime.evaluate",params:{expression,returnByValue:true,awaitPromise:true}}));
    const res=await promise;
    assert(!res.error&&!res.result.exceptionDetails,JSON.stringify(res));
    return res.result.result.value;
  };
  const until=async expression=>{
    for(let i=0;i<80;i++){
      try {if(await evaluate(expression))return;}
      catch(error){
        // Navigation briefly has no default execution context. Retry only
        // that CDP handoff; application exceptions and RPC timeouts still fail.
        if(!/Cannot find (?:default execution )?context|Execution context was destroyed|Inspected target navigated/.test(String(error)))throw error;
      }
      await wait(150);
    }
    try {
      const state=await evaluate(`({url:location.href,ready:document.readyState,hidden:document.hidden,focus:document.hasFocus(),
        root:document.documentElement.className,body:document.body?.outerHTML.slice(0,18000),
        resources:performance.getEntriesByType('resource').map(e=>({name:e.name,duration:e.duration,bytes:e.transferSize}))})`);
      fs.writeFileSync(out+"/webview-wait-failure.json",JSON.stringify({expression,state},null,2));
      fs.writeFileSync(out+"/webview-logcat.txt",adb("logcat","-d","-t","500"));
    } catch(diagnosticError) {console.warn("WebView failure details:",String(diagnosticError));}
    throw Error(expression);
  };
  await until("document.querySelector('#dialog')&&!document.querySelector('#app').inert&&!document.querySelector('.locale-pending')");
  // A loaded debug document can survive while Android has not delivered
  // foreground/focus after reboot. ADB touches require the visible activity.
  await until("!document.hidden && document.hasFocus()");
  // Demo builds expose the native WebView rectangle. Accessibility dumps can
  // stay busy while a creative is animated and return no hierarchy.
  let bounds;
  try {
    const frame = await evaluate("window.Capacitor.Plugins.SeedsMonetization.bannerDiagnostics()");
    if (frame?.webWidth > 0 && frame?.webHeight > 0)
      bounds = [frame.webX,frame.webY,frame.webX+frame.webWidth,frame.webY+frame.webHeight];
  } catch { /* Non-demo builds use Android's accessible hierarchy. */ }
  for(let attempt=0;!bounds && attempt<6;attempt++){
    try {
      // uiautomator can exit successfully without writing a new dump.
      adb("shell","rm","-f","/sdcard/market.xml");
      adb("shell","uiautomator","dump","/sdcard/market.xml");
      bounds=/class="android\.webkit\.WebView"[^>]*bounds="\[(\d+),(\d+)\]\[(\d+),(\d+)\]"/.exec(adb("shell","cat","/sdcard/market.xml"))?.slice(1).map(Number);
      if(bounds)break;
    }catch{}
    await wait(200);
  }
  assert(bounds,"No WebView bounds");
  // Insets and the banner may settle after connect(). Project each gesture
  // through the current native WebView, not a cached startup rectangle.
  async function refreshBounds() {
    try {
      const f=await evaluate("window.Capacitor.Plugins.SeedsMonetization.bannerDiagnostics()");
      if(f?.webWidth>0 && f?.webHeight>0) bounds=[f.webX,f.webY,f.webX+f.webWidth,f.webY+f.webHeight];
    } catch { /* Existing accessibility bounds remain a fallback. */ }
  }
  await evaluate(`(()=>{
    if(window.__seedsNativeInputTrace)return;
    window.__seedsNativeInputTrace=[];
    for(const type of ['pointerdown','pointerup','click']) document.addEventListener(type,event=>{
      const selector=window.__seedsNativeInputSelector;
      window.__seedsNativeInputTrace.push({type,x:event.clientX,y:event.clientY,time:performance.now(),target:event.target.id||event.target.tagName,
        hit:!!selector&&event.composedPath().some(node=>node instanceof Element&&node.matches(selector))});
      if(window.__seedsNativeInputTrace.length>200)window.__seedsNativeInputTrace.shift();
    },true);
  })()`);
  async function tap(selector,scroll=true) {
    await refreshBounds();
    await evaluate(`window.__seedsNativeInputSelector=${JSON.stringify(selector)};window.__seedsNativeInputTrace=[]`);
    const hitTest=`(()=>{
      const e=document.querySelector(${JSON.stringify(selector)});
      if(!e || e.matches(':disabled') || e.closest('[inert]')) return {ok:false};
      const point=()=>{const b=e.getBoundingClientRect(),x=b.x+b.width/2,y=b.y+b.height/2;
        return {x,y,w:innerWidth,h:innerHeight,ok:e.contains(document.elementFromPoint(x,y))};};
      if(${scroll}&&!point().ok)e.scrollIntoView({block:"center",behavior:"instant"});
      return point();
    })()`;
    let p;
    for(let attempt=0;attempt<50;attempt++){
      p=await evaluate(hitTest);
      if(p.ok)break;
      await wait(100);
    }
    if(!p.ok){
      shot("input-failure");
      fs.writeFileSync(out+"/input-failure.json",JSON.stringify({selector,point:p,
        state:await evaluate("({hidden:document.hidden,focus:document.hasFocus(),dialog:document.querySelector('#dialog')?.open,hit:document.elementFromPoint("+Number(p.x??0)+","+Number(p.y??0)+")?.outerHTML})"),
        power:adb("shell","dumpsys","power"),window:adb("shell","dumpsys","window")},null,2));
    }
    assert(p.ok,selector+" "+JSON.stringify(p));
    await refreshBounds();
    adb("shell","input","tap",String(Math.round(bounds[0]+p.x*(bounds[2]-bounds[0])/p.w)),
      String(Math.round(bounds[1]+p.y*(bounds[3]-bounds[1])/p.h)));
    await wait(200);
    const trace=await evaluate("window.__seedsNativeInputTrace");
    fs.appendFileSync(out+"/native-input.jsonl",JSON.stringify({selector,bounds,point:p,events:trace})+"\n");
    assert(trace.some(event=>event.type==="pointerdown"&&event.hit),"Native touch did not reach "+selector);
  }
  async function swipeBoardUp() {
    await refreshBounds();
    const p=await evaluate(`(()=>{
      const r=document.querySelector("#viewport").getBoundingClientRect();
      return {x:r.x+r.width*.5,from:r.y+r.height*.8,to:r.y+r.height*.25,w:innerWidth,h:innerHeight};
    })()`);
    const x=String(Math.round(bounds[0]+p.x*(bounds[2]-bounds[0])/p.w));
    const y=point=>String(Math.round(bounds[1]+point*(bounds[3]-bounds[1])/p.h));
    adb("shell","input","swipe",x,y(p.from),x,y(p.to),"330");
    await wait(350);
  }
  return {evaluate,until,tap,swipeBoardUp,bounds,close:()=>ws.close()};

}

async function disk(predicate) {
  for(let i=0;i<60;i++){
    try{const p=profiles().values[progress];if(p&&predicate(p))return p;}catch{}
    await wait(150);
  }
  throw Error("Expected durable profile state was not found");
}
async function observeBridge(ui) {
  assert(await ui.evaluate(`(()=>{
    const cap=window.Capacitor,original=cap.nativePromise;
    if(typeof original!=="function")throw Error("Native promise transport missing");
    window.__issue54Events=[];
    cap.nativePromise=function(plugin,method,options){
      const match=plugin==="SeedsMonetization"&&method==="report"&&options?.name?.startsWith("classic_add_");
      const copy=match?JSON.parse(JSON.stringify(options)):null;
      const result=original.apply(this,arguments);
      if(!match)return result;
      return Promise.resolve(result).then(ack=>{
        window.__issue54Events.push({event:copy,accepted:ack?.accepted===true});
        return ack;
      });
    };
    return true;
  })()`));
}
const names = 'window.__issue54Events?.map(x=>x.event.name)';
async function hasEvent(ui,name) {
  await ui.until(`(${names}??[]).includes(${JSON.stringify(name)})`);
}
async function getEvents(ui) {
  const events=await ui.evaluate("window.__issue54Events");
  assert(events.every(x=>x.accepted),"Native rejected Add telemetry");
  return events.map(x=>x.event);
}
const traces=[];
async function scenario(theme) {
  adb("shell","pm","clear",app);launch();
  let ui=await connect(),recorder;
  try {
    await ui.until("document.querySelector('.game').dataset.mode==='notebook'&&!document.querySelector('#dialog').open");
    const fresh=await disk(p=>p.active==="book-v1-1");
    assert.equal(fresh.meta.classicFirstAttempt,"pending","Clean opening must not count its inactive Classic");
    await ui.tap("#menu");await ui.tap("#classic-mode");
    const hasResume=await ui.evaluate("!document.querySelector('#classic-entry').hidden");
    if(hasResume)await ui.tap("#classic-resume");else await ui.tap("button[data-classic-level]");
    if(await ui.evaluate("!document.querySelector('#confirm-content').hidden&&document.querySelector('#dialog').open"))await ui.tap("#confirm-new");
    await ui.until("document.querySelector('.game').dataset.mode==='classic'&&!document.querySelector('#dialog').open");
    let p=await disk(p=>p.active==="classic"&&p.meta.classicFirstAttempt!=="pending");
    const attempt=p.meta.attempts.classic.id;
    assert.equal(p.meta.classicFirstAttempt,attempt);
    // Deterministic diagnostic fixture: last legal pair 1+9, remaining 3 and 4.
    // First-entry provenance above was real; the following field is QA only.
    p.sessions.classic={rules:1,current:{board:[1,9,3,4],scroll:0,moves:0,additions:0},packedHistory:[]};
    delete p.meta.attempts.classic.classicAdd;
    delete p.meta.classicRun;delete p.meta.classicDeals;
    const s={...profiles().values[settings],theme,languageChoice:"ru",reminders:false,sound:false,vibration:false};
    ui.close();ui=null;
    await fixture({[progress]:p,[settings]:s});
    launch();ui=await connect();await observeBridge(ui);await ui.tap("#resume");
    await ui.until("document.querySelector('#remaining').textContent==='4'&&!document.querySelector('#dialog').open");
    adb("shell","rm","-f","/sdcard/add54.mp4");
    recorder=spawn("adb",["shell","screenrecord","--bit-rate","1500000","--time-limit","90","/sdcard/add54.mp4"],{stdio:"ignore"});
    await wait(350);shot(theme+"-before");
    await ui.tap('#board [data-index="0"]');await ui.tap('#board [data-index="1"]');
    await ui.until("document.querySelector('#remaining').textContent==='2' && !document.querySelector('#no-moves-card').hidden");
    await hasEvent(ui,"classic_add_available");await hasEvent(ui,"classic_add_prompt_shown");
    const firstEvents=await getEvents(ui);
    const available=firstEvents.find(e=>e.name==="classic_add_available"),shown=firstEvents.find(e=>e.name==="classic_add_prompt_shown");
    assert.equal(available.data.attempt,attempt);assert.equal(available.data.episode,shown.data.episode);
    assert.equal(available.data.source,"transition");assert.equal(available.data.classic_attempt_kind,"first");
    const ep=await disk(p=>p.meta.attempts.classic.classicAdd?.shown===true);
    assert.equal(ep.meta.attempts.classic.classicAdd.id,available.data.episode);
    const geometry=await ui.evaluate(`(()=>['no-moves-primary','add'].map(id=>{
      const e=document.getElementById(id),r=e.getBoundingClientRect();
      return {id,text:e.textContent.trim(),hit:e.contains(document.elementFromPoint(r.x+r.width/2,r.y+r.height/2)),inside:r.x>=0&&r.y>=0&&r.right<=innerWidth&&r.bottom<=innerHeight};
    }))()`);
    assert(geometry.some(g=>g.hit&&g.inside&&g.text.includes("Добавить")),"No visible Add action");
    shot(theme+"-prompt");await wait(600);
    ui.close();ui=null;stop();launch();ui=await connect();await observeBridge(ui);await ui.tap("#resume");
    await ui.until("!document.querySelector('#no-moves-card').hidden");
    const restored=await disk(p=>p.meta.attempts.classic.classicAdd?.id===available.data.episode);
    assert.equal(restored.meta.attempts.classic.classicAdd.shown,true);
    await wait(600);shot(theme+"-restored");
    const replay=await getEvents(ui);
    for(const event of replay.filter(e=>e.name==="classic_add_available"||e.name==="classic_add_prompt_shown"))
      assert(firstEvents.some(old=>old.data.event_id===event.data.event_id),"New observation ID on resume");
    await ui.tap("#no-moves-primary");await hasEvent(ui,"classic_add_success");
    const saved=await disk(p=>p.sessions.classic.current.additions===1);
    const afterEvents=await getEvents(ui);
    const success=afterEvents.find(e=>e.name==="classic_add_success");
    assert.equal(success.data.attempt,attempt);assert.equal(success.data.episode,available.data.episode);assert.equal(success.data.added,2);
    assert.equal(saved.sessions.classic.current.board.filter(Boolean).length,4);
    shot(theme+"-after");await wait(700);
    traces.push({theme,attempt,geometry,firstEvents,replay,afterEvents,oldEpisode:available.data.episode,newEpisode:saved.meta.attempts.classic.classicAdd?.id,firstEntryFromActualFreshBook:true,fixture:[1,9,3,4]});
    fs.writeFileSync(out+"/events.json",JSON.stringify(traces,null,2));
  }finally{
    if(recorder){
      try{adb("shell","pkill","-2","screenrecord");}catch{}
      if(recorder.exitCode===null)await Promise.race([new Promise(r=>recorder.once("exit",r)),wait(3000)]);
      try{adb("pull","/sdcard/add54.mp4",out+"/"+theme+".mp4");}catch{}
      recorder.kill();
    }
    ui?.close();stop();
  }
}
assert(candidate,"Candidate APK path required");
fs.writeFileSync(out+"/source.json",JSON.stringify({source:process.env.GITHUB_SHA,sha256:createHash("sha256").update(fs.readFileSync(candidate)).digest("hex"),package:app,method:"Android API35 emulator; actual debug APK, ADB taps, observed native ACKs; no analytics key or live user"},null,2));
adb("install",candidate);
adb("shell","settings","put","system","font_scale","1");
adb("shell","wm","size","640x1136");
await scenario("light");await scenario("dark");
console.log("Issue54 Android evidence PASS");
