import {
  Capacitor,
  registerPlugin,
  type PluginListenerHandle,
} from "@capacitor/core";
import { metadata, type Progress } from "./progress";
export type NotificationState = {
  granted: boolean;
  available: boolean;
  entry?: boolean;
  reviewAvailable?: boolean;
  reviewActive?: boolean;
  reviewToken?: string;
};
export type ReviewReply = {status: string; token?: string; safeToResume?: boolean; active?: boolean; launched?: boolean};
export interface EngagementBridge {
  configuration(): Promise<NotificationState>;
  requestNotifications(): Promise<NotificationState>;
  review(options?: {token?: string}): Promise<ReviewReply>;
  prepareReview?(): Promise<ReviewReply>;
  reviewState?(options?: {token?: string}): Promise<ReviewReply>;
  openNotificationSettings?(): Promise<void>;
  addListener(
    name: "dailyOpen",
    listener: () => void,
  ): Promise<PluginListenerHandle>;
}
declare global {
  interface Window {
    __SEEDS_ENGAGEMENT_TEST__?: EngagementBridge;
  }
}
export const engagementBridge =
  import.meta.env.DEV &&
  typeof window !== "undefined" &&
  window.__SEEDS_ENGAGEMENT_TEST__
    ? window.__SEEDS_ENGAGEMENT_TEST__
    : Capacitor.getPlatform() === "android"
      ? registerPlugin<EngagementBridge>("SeedsEngagement")
      : undefined;
/** A lost native callback must not leave the game paused indefinitely. */
export async function requestNotificationPermission(
  bridge: EngagementBridge,
  timeoutMs = 20000,
): Promise<NotificationState> {
  let timer: ReturnType<typeof setTimeout> | undefined;
  try {
    return await Promise.race([
      bridge.requestNotifications(),
      new Promise<never>((_, reject) => {
        timer = setTimeout(
          () => reject(new Error("notification_timeout")),
          timeoutMs,
        );
      }),
    ]);
  } finally {
    clearTimeout(timer);
  }
}
export function experience(p: Progress) {
  return (metadata(p).engagement ??= {
    activeMs: 0,
    sessions: 0,
    reviewAttempts: 0,
  });
}
export function reviewEligible(p: Progress, now = Date.now()) {
  const e = experience(p);
  return (
    !e.reviewDone &&
    e.sessions >= 2 &&
    e.activeMs >= 600000 &&
    e.reviewAttempts < 2 &&
    (e.lastReviewAt === undefined || now - e.lastReviewAt >= 30 * 86400000)
  );
}

/** Preparation has no external UI. Its deadline never retries the native call. */
export async function prepareStoreReview(bridge: EngagementBridge, timeoutMs = 11000): Promise<ReviewReply> {
  if (!bridge.prepareReview) return {status: "ready"}; // Historical controlled bridge fixtures.
  let timer: ReturnType<typeof setTimeout> | undefined;
  try {
    return await Promise.race([bridge.prepareReview(), new Promise<ReviewReply>(resolve => {
      timer=setTimeout(()=>resolve({status:"prepare_timeout"}),timeoutMs);
    })]);
  } catch { return {status:"prepare_error"}; }
  finally { clearTimeout(timer); }
}
/** A launch deadline alone cannot resume an app underneath an external window.
 * Native state supplies the game-window/lifecycle evidence, even if the reply is lost.
 * A missing state RPC stays blocked until that evidence is available or a cold boot.
 */
export async function launchStoreReview(bridge: EngagementBridge, token?: string, intervalMs = 500, resumeOnly = false): Promise<ReviewReply> {
  let settled=false;
  let stateCall: Promise<ReviewReply | undefined> | undefined;
  let timer: ReturnType<typeof setTimeout> | undefined;
  return new Promise<ReviewReply>(resolve=>{
    const finish=(reply: ReviewReply)=>{if(settled)return;settled=true;clearTimeout(timer);resolve(reply);};
    if(!resumeOnly)void Promise.resolve().then(()=>bridge.review({token})).then(finish,()=>{
      // A rejected transport is not proof that the external window closed.
      if(!bridge.reviewState) finish({status:"bridge_error"});
    });
    const poll=async()=>{
      if(settled || !bridge.reviewState)return;
      // Bound a lost state callback too, without treating it as safe-to-resume.
      stateCall ??= Promise.resolve().then(()=>bridge.reviewState!({token})).catch(()=>undefined).finally(()=>{stateCall=undefined;});
      const state=await Promise.race([stateCall,
        new Promise<undefined>(r=>setTimeout(r,intervalMs))]);
      if(settled)return;
      if(state?.safeToResume && !state.active)finish(state);
      else timer=setTimeout(poll,intervalMs);
    };
    if(bridge.reviewState)timer=setTimeout(poll,intervalMs);
  });
}
export function reviewPrepareEligible(p: Progress, now=Date.now()) {
  const at=experience(p).lastReviewPrepareAt;
  return at===undefined || now-at>=86400000;
}
