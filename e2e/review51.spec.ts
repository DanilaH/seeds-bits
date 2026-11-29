import { openClassicNew, resumeStoredGame } from "./restore-game";
import { test, expect, type Page } from "@playwright/test";
const key = "seeds-bits.progress.v2";
async function seed(
  page: Page,
  options: {
    daily?: boolean;
    run?: number;
    review?: boolean;
    entry?: boolean;
    large?: boolean;
    denied?: boolean;
    granted?: boolean;
    reminders?: boolean;
    archive?: boolean;
    freshSettings?: boolean;
  } = {},
) {
  await page.clock.setFixedTime(new Date("2026-11-08T12:00:00"));
  await page.addInitScript(
    ({ key, options }) => {
      const w = window as any;
      w.engagementCalls = [];
      w.adShows = [];
      w.permission = options.granted || options.review || sessionStorage.permission110 === "true";
      if (!sessionStorage.seed110) {
        sessionStorage.seed110 = "1";
        const snap = (board: number[]) => ({
          rules: 1,
          current: { board, moves: 0, additions: 0, scroll: 0 },
          history: [],
        });
        const active = options.archive
          ? "daily-v1-2026-11-07"
          : options.daily
            ? "daily-v1-2026-11-08"
            : "classic";
        if (!options.freshSettings)
          localStorage.setItem(
            "seeds-bits.settings.v1",
            JSON.stringify({
              tutorialDone: true,
              reminders: options.reminders,
            }),
          );
        localStorage.setItem(
          key,
          JSON.stringify({
            version: 3,
            active,
            sessions: {
              classic: snap(
                options.large
                  ? Array(900).fill(5)
                  : options.review
                    ? [5, 5]
                    : [5, 5, 5, 5, 5, 5],
              ),
              "daily-v1-2026-11-08": snap([5, 5]),
              ...(options.archive
                ? { "daily-v1-2026-11-07": snap([5, 5]) }
                : {}),
            },
            hints: {},
            done: [],
            seen: [],
            meta: {
              version: 2,
              wallet: 4,
              since: "2026-11-01",
              completed: 0,
              unassisted: 0,
              attempts: {
                classic: { id: "classic110", completed: false },
                "daily-v1-2026-11-08": { id: "daily110", completed: false },
              },
              daily: options.run
                ? {
                    lastDay: "2026-11-07",
                    count: options.run,
                    best: options.run,
                    reward: 0,
                  }
                : undefined,
              engagement: options.review
                ? { sessions: 1, activeMs: 600000, reviewAttempts: 0 }
                : undefined,
            },
          }),
        );
      }
      w.__SEEDS_ADS_TEST__ = {
        initialize: async () => ({ enabled: true, test: true }),
        addListener: async () => ({ remove: async () => {} }),
        preload: async () => {},
        banner: async (o:any) => { (w.bannerStates ??= []).push(o.visible); },
        pending: async () => ({}),
        acknowledge: async () => {},
        report: async (o: any) => {
          w.engagementCalls.push(o);
        },
        show: async (o: any) => {
          w.adShows.push(o);
          return { status: "unavailable" };
        },
      };
      w.__SEEDS_ENGAGEMENT_TEST__ = {
        configuration: async () => ({
          reviewAvailable: w.reviewAvailable !== false,
          reviewActive: sessionStorage.reviewPending === "true",
          reviewToken: "same-native-flow",
          available: true,
          granted: w.permission,
          entry: options.entry && !sessionStorage.entryUsed,
        }),
        requestNotifications: async () => {
          w.engagementCalls.push({ name: "permission_request" });
          w.permission = !options.denied;
          sessionStorage.permission110 = String(w.permission);
          return { available: true, granted: w.permission };
        },
        openNotificationSettings: async () => {
          w.engagementCalls.push({ name: "system_notification_settings" });
        },
        reviewState: async () => ({status:sessionStorage.reviewPending === "true" ? "launching" : "finished",active:sessionStorage.reviewPending === "true",safeToResume:sessionStorage.reviewPending !== "true"}),
        review: async () => {
          sessionStorage.reviewLaunches=String(Number(sessionStorage.reviewLaunches??0)+1);
          w.engagementCalls.push({ name: "native_review" });
          return { status: "finished" };
        },
        addListener: async () => ({ remove: async () => {} }),
      };
      sessionStorage.entryUsed = "1";
      // The first cold configuration is explicitly returned once, not on subsequent reloads.
      if (options.entry && !sessionStorage.didEntry) {
        sessionStorage.didEntry = "1";
        w.__SEEDS_ENGAGEMENT_TEST__.configuration = async () => ({
          available: true,
          granted: false,
          entry: true,
        });
      }
    },
    { key, options },
  );
  await page.goto("/");
}
async function stored(page: Page) {
  return page.evaluate((k) => JSON.parse(localStorage.getItem(k)!), key);
}
async function remove(page: Page) {
  await page.locator("#board button").nth(0).click();
  await page.locator("#board button").nth(1).click();
  await expect(page.locator("#remaining")).toHaveText("0");
}


for(const status of ['not_installed','unauthorized','outdated','limited','invalid_info','user_banned','app_banned','sdk_error','prepare_timeout'])test(`RV01 ${status} preparation leaves both launch attempts intact and backs off`,async({page})=>{
 await seed(page,{review:true});await page.evaluate(status=>{
  (window as any).preparations=0;(window as any).__SEEDS_ENGAGEMENT_TEST__.prepareReview=async()=>{(window as any).preparations++;return{status};};
 },status);await page.locator('#resume').click();await remove(page);
 await expect.poll(()=>page.evaluate(()=>(window as any).preparations)).toBe(1);
 await expect.poll(async()=>Boolean((await stored(page)).meta.engagement.lastReviewPrepareAt)).toBe(true);
 await page.waitForTimeout(1200);
 const e=(await stored(page)).meta.engagement;expect(e.reviewAttempts).toBe(0);expect(e.lastReviewAt).toBeUndefined();
 expect(await page.locator('#app').evaluate(e=>e.inert)).toBe(false);
 await page.reload();await page.locator('#resume').click();await page.waitForTimeout(1000);
 expect(await page.evaluate(()=>(window as any).engagementCalls.filter((e:any)=>e.name==='native_review').length)).toBe(0);
});
test('RV01 exists during prepare terminates automatic requests without spending attempts',async({page})=>{
 await seed(page,{review:true});await page.evaluate(()=>{(window as any).__SEEDS_ENGAGEMENT_TEST__.prepareReview=async()=>({status:'exists'});});
 await page.locator('#resume').click();await remove(page);await expect.poll(async()=>(await stored(page)).meta.engagement.reviewDone).toBe(true);expect((await stored(page)).meta.engagement.reviewAttempts).toBe(0);
});
test('RV01 a confirmed native prelaunch refusal refunds reservation and does not claim a rating',async({page})=>{
 await seed(page,{review:true});await page.evaluate(()=>{(window as any).__SEEDS_ENGAGEMENT_TEST__.review=async()=>({status:'invalid_info',launched:false});});
 await page.locator('#resume').click();await remove(page);
 await expect.poll(()=>page.evaluate(()=>(window as any).engagementCalls.some((e:any)=>e.name==='review_flow'&&e.data?.status==='invalid_info'))).toBe(true);
 expect((await stored(page)).meta.engagement.reviewAttempts).toBe(0);expect((await stored(page)).meta.engagement.lastReviewAt).toBeUndefined();
});
test('RV01 concurrent result ticks cannot launch twice; leaving during prepare spends no attempt',async({page})=>{
 await seed(page,{review:true});await page.evaluate(()=>{(window as any).preparations=0;(window as any).__SEEDS_ENGAGEMENT_TEST__.prepareReview=()=>new Promise(r=>{(window as any).preparations++;(window as any).finishPrepare=r;});});
 await page.locator('#resume').click();await remove(page);await expect.poll(()=>page.evaluate(()=>(window as any).preparations)).toBe(1);
 await page.waitForTimeout(1300);expect(await page.evaluate(()=>(window as any).preparations)).toBe(1);expect(await page.locator('#app').evaluate(e=>e.inert)).toBe(false);
 await page.locator('#result-home').click();await page.evaluate(()=>(window as any).finishPrepare({status:'ready'}));await page.waitForTimeout(300);
 expect((await stored(page)).meta.engagement.reviewAttempts).toBe(0);expect(await page.locator('#dialog').evaluate((e:HTMLDialogElement)=>e.open)).toBe(true);
});
test('RV02 hung launch stays paused while native external window is active, resumes input and banner after native proof',async({page})=>{
 await seed(page,{review:true});await page.evaluate(()=>{
  const w=window as any;w.reviewState={status:'launching',active:true,safeToResume:false};
  w.__SEEDS_ENGAGEMENT_TEST__.review=()=>new Promise(()=>{});w.__SEEDS_ENGAGEMENT_TEST__.reviewState=async()=>w.reviewState;
 });await page.locator('#resume').click();await remove(page);
 await expect.poll(()=>page.locator('#app').evaluate(e=>e.inert)).toBe(true);
 await expect.poll(()=>page.evaluate(()=>(window as any).bannerStates?.at(-1))).toBe(false);expect((await stored(page)).meta.engagement.reviewAttempts).toBe(1);
 await page.waitForTimeout(1500);expect(await page.locator('#app').evaluate(e=>e.inert)).toBe(true);
 await page.evaluate(()=>(window as any).reviewState={status:'recovered_foreground',active:false,safeToResume:true,launched:true});
 await expect.poll(()=>page.locator('#app').evaluate(e=>e.inert)).toBe(false);
 await expect.poll(()=>page.evaluate(()=>(window as any).bannerStates?.at(-1))).toBe(true);
 await page.locator('#result-home').click();await expect(page.locator('#classic-mode')).toBeVisible();
 expect((await stored(page)).meta.engagement.reviewAttempts).toBe(1);
 expect(await page.evaluate(()=>(window as any).engagementCalls.some((e:any)=>e.name==='review_submitted'))).toBe(false);
});
test('RV03 non-RuStore configuration never prepares or reserves a launch',async({page})=>{
 await page.addInitScript(()=>(window as any).reviewAvailable=false);await seed(page,{review:true});await page.locator('#resume').click();await remove(page);await page.waitForTimeout(1300);
 expect((await stored(page)).meta.engagement.reviewAttempts).toBe(0);expect((await stored(page)).meta.engagement.lastReviewPrepareAt).toBeUndefined();
});

test('RV02 reload reattaches to the existing native form without duplicating launch or spending another attempt',async({page})=>{
 await seed(page,{review:true});
 await page.evaluate(()=>{
  const w=window as any;w.__SEEDS_ENGAGEMENT_TEST__.review=()=>{sessionStorage.reviewPending='true';sessionStorage.reviewLaunches=String(Number(sessionStorage.reviewLaunches??0)+1);return new Promise(()=>{});};
 });
 await page.locator('#resume').click();await remove(page);await expect.poll(()=>page.locator('#app').evaluate(e=>e.inert)).toBe(true);
 await page.reload();await expect.poll(()=>page.locator('#app').evaluate(e=>e.inert)).toBe(true);
 expect(await page.evaluate(()=>sessionStorage.reviewLaunches)).toBe('1');expect((await stored(page)).meta.engagement.reviewAttempts).toBe(1);
 await page.evaluate(()=>sessionStorage.reviewPending='false');await expect.poll(()=>page.locator('#app').evaluate(e=>e.inert)).toBe(false);
 expect((await stored(page)).meta.engagement.reviewAttempts).toBe(1);
});
test('RV01 failed reservation write prevents native launch and restores only its budget across reload',async({page})=>{
 await seed(page,{review:true});await page.evaluate(key=>{
  const original=Storage.prototype.setItem,w=window as any;w.reservationWriteFailed=false;
  Storage.prototype.setItem=function(k,v){
   if(k===key && JSON.parse(v).meta?.engagement?.reviewAttempts===1){w.reservationWriteFailed=true;throw new DOMException('held reservation','QuotaExceededError');}
   return original.call(this,k,v);
  };
 },key);
 await page.locator('#resume').click();await remove(page);
 await expect.poll(()=>page.evaluate(()=>(window as any).reservationWriteFailed)).toBe(true);
 await expect.poll(async()=>(await stored(page)).meta.engagement.reviewAttempts).toBe(0);
 expect((await stored(page)).meta.engagement.lastReviewAt).toBeUndefined();
 expect(await page.evaluate(()=>(window as any).engagementCalls.filter((e:any)=>e.name==='native_review').length)).toBe(0);
 await page.reload();expect((await stored(page)).meta.engagement.reviewAttempts).toBe(0);expect((await stored(page)).meta.engagement.lastReviewPrepareAt).toBeTruthy();
});
