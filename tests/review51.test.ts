import {test,expect,vi,afterEach} from 'vitest';
import {fresh,metadata,readProgress,serializeProgress} from '../src/progress';
import {experience,reviewEligible,reviewPrepareEligible,prepareStoreReview,launchStoreReview,type EngagementBridge} from '../src/engagement';
afterEach(()=>vi.useRealTimers());
const bridge=(v:Partial<EngagementBridge>)=>v as EngagementBridge;
test('RV01 old launch counters/done survive serialization, new prepare time has independent 24h backoff',()=>{
 const p=fresh(),e=experience(p);Object.assign(e,{sessions:2,activeMs:600000,reviewAttempts:1,lastReviewAt:100,lastReviewPrepareAt:200});
 expect(reviewEligible(p,100+30*86400000)).toBe(true);expect(reviewEligible(p,100+30*86400000-1)).toBe(false);
 expect(reviewPrepareEligible(p,200+86400000-1)).toBe(false);expect(reviewPrepareEligible(p,200+86400000)).toBe(true);
 expect(metadata(readProgress(serializeProgress(p))).engagement).toEqual(e);
 e.reviewDone=true;expect(reviewEligible(p,Number.MAX_SAFE_INTEGER)).toBe(false);
});
test('RV01 corrupt optional backoff cannot reset the launch budget or done marker',()=>{
 const p=fresh();Object.assign(experience(p),{reviewAttempts:2,lastReviewAt:123,reviewDone:true});
 const raw=JSON.parse(serializeProgress(p));raw.meta.engagement.lastReviewPrepareAt='bad';
 expect(metadata(readProgress(JSON.stringify(raw))).engagement).toMatchObject({reviewAttempts:2,lastReviewAt:123,reviewDone:true});
});
test('RV02 hung prepare is bounded, invoked once, late success does not relaunch',async()=>{
 vi.useFakeTimers();let resolve!:(v:any)=>void;const call=vi.fn(()=>new Promise<any>(r=>resolve=r));
 const p=prepareStoreReview(bridge({prepareReview:call}),100);await vi.advanceTimersByTimeAsync(100);
 expect(await p).toEqual({status:'prepare_timeout'});resolve({status:'ready'});expect(call).toHaveBeenCalledTimes(1);
});
test('RV02 a missing launch callback never releases a still active external window',async()=>{
 vi.useFakeTimers();let state:any={status:'launching',active:true,safeToResume:false};
 const review=vi.fn(()=>new Promise<any>(()=>{})),poll=vi.fn(async()=>state),done=vi.fn();
 const p=launchStoreReview(bridge({review,reviewState:poll}),'one',50).then(done);
 await vi.advanceTimersByTimeAsync(30000);expect(done).not.toHaveBeenCalled();expect(review).toHaveBeenCalledTimes(1);
 state={status:'recovered_foreground',active:false,safeToResume:true};await vi.advanceTimersByTimeAsync(100);await p;
 expect(done).toHaveBeenCalledWith(state);
});
test('RV02 loss of state RPC does not flood native calls; terminal callback still completes once',async()=>{
 vi.useFakeTimers();let finish!:(v:any)=>void;
 const review=vi.fn(()=>new Promise<any>(r=>finish=r)),state=vi.fn(()=>new Promise<any>(()=>{}));
 const p=launchStoreReview(bridge({review,reviewState:state}),'one',50);
 await vi.advanceTimersByTimeAsync(30000);expect(state).toHaveBeenCalledTimes(1);
 finish({status:'finished'});expect(await p).toEqual({status:'finished'});expect(review).toHaveBeenCalledTimes(1);
});

test('RV02 WebView restore attaches to native state without another launch',async()=>{
 vi.useFakeTimers();let state:any={status:'launching',active:true,safeToResume:false};
 const review=vi.fn(async()=>({status:'finished'}));const p=launchStoreReview(bridge({review,reviewState:async()=>state}),'saved',50,true);
 await vi.advanceTimersByTimeAsync(1000);expect(review).not.toHaveBeenCalled();
 state={status:'finished',active:false,safeToResume:true};await vi.advanceTimersByTimeAsync(100);expect(await p).toEqual(state);
});
