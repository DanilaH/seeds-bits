// QA driver only: real pinned RuStore SDK, eligible saved fixture, no fake review bridge.
import {execFileSync} from 'node:child_process';
import fs from 'node:fs';
import assert from 'node:assert/strict';
import {createHash} from 'node:crypto';
const apk=process.argv[2],app='com.seedsbits.game.preview',out='test-results/markets-android';fs.mkdirSync(out,{recursive:true});
const adb=(...args)=>execFileSync('adb',args,{encoding:'utf8',timeout:60000,maxBuffer:8e6}).trim();
const wait=ms=>new Promise(r=>setTimeout(r,ms));
const report={source:process.env.GITHUB_SHA,sdk:'ru.rustore.sdk:review:10.5.2',package:app,apkSha256:createHash('sha256').update(fs.readFileSync(apk)).digest('hex'),signing:'temporary CI acceptance certificate; debuggable candidate',physicalPhone:false,realForm:'NOT_TESTED_UNPUBLISHED_PREVIEW',cases:[]};
const checkpoint=()=>fs.writeFileSync(out+'/review51-real-sdk.json',JSON.stringify(report,null,2));
async function run(label){
 adb('shell','svc','power','stayon','true');adb('shell','input','keyevent','KEYCODE_WAKEUP');adb('shell','wm','dismiss-keyguard');
 adb('install','-r',apk);adb('shell','am','force-stop',app);adb('shell','pm','clear',app);
 report.apkVersion=adb('shell','dumpsys','package',app).split('\n').filter(s=>/versionCode=|versionName=/.test(s));checkpoint();
 const p={version:3,active:'classic',sessions:{classic:{rules:1,current:{board:[5,5],moves:0,additions:0,scroll:0},history:[]}},done:[],seen:[],hints:{},meta:{version:2,wallet:0,since:'2026-11-01',completed:0,unassisted:0,attempts:{classic:{id:'review51-native',completed:false}},engagement:{sessions:2,activeMs:600000,reviewAttempts:0}}};
 const esc=v=>v.replaceAll('&','&amp;').replaceAll('<','&lt;').replaceAll('"','&quot;');
 const xml=`<?xml version="1.0" encoding="utf-8"?><map><string name="seeds-bits.progress.v2">${esc(JSON.stringify(p))}</string><string name="seeds-bits.settings.v1">${esc(JSON.stringify({tutorialDone:true,reminders:false,sound:false,vibration:false}))}</string></map>`;
 fs.writeFileSync(out+'/review51-fixture.xml',xml);adb('push',out+'/review51-fixture.xml','/data/local/tmp/review51.xml');
 adb('shell',`run-as ${app} mkdir -p shared_prefs`);
 adb('shell',`run-as ${app} sh -c 'cat /data/local/tmp/review51.xml > shared_prefs/CapacitorStorage.xml'`);
 adb('logcat','-c');adb('shell','am','start','-W','-n',app+'/.MainActivity');let target;
 for(let i=0;i<80;i++){try{adb('forward','tcp:9225','localabstract:webview_devtools_remote_'+adb('shell','pidof',app));target=(await(await fetch('http://127.0.0.1:9225/json/list')).json()).find(t=>t.type==='page'&&/^https?:\/\/localhost/.test(t.url));if(target)break;}catch{}await wait(200);}
 assert(target,'game debug WebView');const ws=new WebSocket(target.webSocketDebuggerUrl);await new Promise((r,j)=>{ws.onopen=r;ws.onerror=j;});let seq=0;const pending=new Map();
 ws.onmessage=({data})=>{const m=JSON.parse(data);pending.get(m.id)?.(m);};
 async function evaluate(expression){const id=++seq;return await new Promise((resolve,reject)=>{const timer=setTimeout(()=>{pending.delete(id);reject(Error('CDP deadline'));},15000);pending.set(id,m=>{clearTimeout(timer);pending.delete(id);if(m.error||m.result.exceptionDetails)reject(Error(JSON.stringify(m)));else resolve(m.result.result.value);});ws.send(JSON.stringify({id,method:'Runtime.evaluate',params:{expression,returnByValue:true,awaitPromise:true}}));});}
 async function until(expression){
  for(let i=0;i<100;i++){if(await evaluate(expression))return;await wait(150);}throw Error('game precondition: '+expression);
 }
 try{
  await until("!document.hidden && document.hasFocus()");
  // A constructed #resume is not proof that boot opened its protected menu.
  await until("document.querySelector('#dialog')?.open && !document.querySelector('#app').inert && !document.documentElement.classList.contains('locale-pending')");
  const before=await evaluate("window.Capacitor.Plugins.Preferences.get({key:'seeds-bits.progress.v2'}).then(r=>JSON.parse(r.value))");
  assert(before.meta.engagement.sessions>=2 && before.meta.engagement.activeMs>=600000,'eligible fixture must have completed boot');
  await evaluate("document.querySelector('#resume').click()");
  await until("!document.querySelector('#dialog').open && document.querySelector('#remaining').textContent==='2'");
  await evaluate("document.querySelector('#board [data-index=\"0\"]').click()");await evaluate("document.querySelector('#board [data-index=\"1\"]').click()");
  await until("document.querySelector('#remaining').textContent==='0'");
  let status,logs;
  for(let i=0;i<100;i++){logs=adb('logcat','-d','-s','SeedsReview:I','*:S');status=/result=([a-z_]+)/.exec(logs)?.[1];if(status)break;await wait(200);}
  assert(status,'real SDK preparation did not reach a bounded result');assert.notEqual(status,'ready','Unpublished preview must not be treated as a reviewed app');
  const snapshot=await evaluate("window.Capacitor.Plugins.Preferences.get({key:'seeds-bits.progress.v2'}).then(r=>JSON.parse(r.value))");
  assert.equal(snapshot.meta.engagement.reviewAttempts,0);assert.equal(snapshot.meta.engagement.lastReviewAt,undefined);assert(snapshot.meta.engagement.lastReviewPrepareAt);
  assert.equal(snapshot.meta.completed,1);assert.deepEqual(snapshot.sessions.classic.current.board,[]);
  assert.equal(await evaluate("document.querySelector('#app').inert"),false);
  await evaluate("document.querySelector('#result-home').click()");await until("document.querySelector('#dialog').open");
  const c={label,status,launchAttempts:0,preparedBackoffSaved:true,inputRestored:true,gameProgressPreserved:true,classes:[...logs.matchAll(/error_class=([A-Za-z0-9_$]+)/g)].map(m=>m[1])};
  report.cases.push(c);fs.writeFileSync(out+`/review51-${label}-logcat.txt`,logs);fs.writeFileSync(out+`/review51-${label}.png`,execFileSync('adb',['exec-out','screencap','-p']));checkpoint();
 }catch(error){
  try{
   const state=await evaluate(`(async()=>({remaining:document.querySelector('#remaining')?.textContent,dialog:document.querySelector('#dialog')?.open,inert:document.querySelector('#app')?.inert,hidden:document.hidden,focus:document.hasFocus(),persistence:document.querySelector('.game')?.dataset.persistence,configuration:await window.Capacitor.Plugins.SeedsEngagement.configuration(),saved:JSON.parse((await window.Capacitor.Plugins.Preferences.get({key:'seeds-bits.progress.v2'})).value)}))()`);
   fs.writeFileSync(out+`/review51-${label}-failure.json`,JSON.stringify({error:String(error),state},null,2));
   fs.writeFileSync(out+`/review51-${label}-failure.png`,execFileSync('adb',['exec-out','screencap','-p']));
   fs.writeFileSync(out+`/review51-${label}-failure-logcat.txt`,adb('logcat','-d','-t','600'));
  }catch(diagnostic){report.diagnosticError=String(diagnostic);}
  throw error;
 }finally{ws.close();adb('shell','am','force-stop',app);adb('uninstall',app);}
}
try{
 assert(!adb('shell','pm','list','packages','ru.vk.store').includes('package:ru.vk.store'),'isolated CI must start without RuStore');
 await run('without-store');
 if(process.env.SEEDS_REVIEW_STORE_APK){
  let installed=false;
  try{adb('install','-r',process.env.SEEDS_REVIEW_STORE_APK);installed=true;}catch(error){
   // Some emulator images offer ARM translation only with an explicit ABI.
   try{adb('install','-r','--abi','arm64-v8a',process.env.SEEDS_REVIEW_STORE_APK);installed=true;}catch(second){report.storeBlocker={status:'INSTALL_BLOCKED',reason:String(second).slice(-1200),abis:adb('shell','getprop','ro.product.cpu.abilist')};checkpoint();}
  }
  if(installed){report.storePackage=adb('shell','dumpsys','package','ru.vk.store').split('\n').filter(s=>/versionCode=|versionName=|primaryCpuAbi=/.test(s));await run('store-installed-no-account');adb('uninstall','ru.vk.store');}
 }
 report.status=report.storeBlocker?'PARTIAL_STORE_ABI_BLOCKED':'PASS';checkpoint();
}finally{checkpoint();}
