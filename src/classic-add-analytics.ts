/** Issue #54: local observation identity and exact-save proof for Add telemetry.
 * No gameplay or reward authority belongs here. The existing bounded analytics
 * journal is the durable transport. Pending proofs live only until a write
 * either contains the accepted Add board or discards a rolled-back event.
 */
import { localId } from "./local-random";
import type { AnalyticsEvent } from "./analytics";
import type { Session } from "./core";

export type ClassicAddEpisode = { id: string; shown: boolean };
export type ClassicAttemptKind = "first" | "later" | "unknown";
export function readClassicAddEpisode(value: unknown): ClassicAddEpisode | undefined {
  if (!value || typeof value !== "object") return;
  const x = value as Partial<ClassicAddEpisode>;
  if (typeof x.id !== "string" || !x.id.length || x.id.length > 100 || typeof x.shown !== "boolean") return;
  return {id: x.id, shown: x.shown};
}
export function classicAttemptKind(first: string | undefined, attempt: string): ClassicAttemptKind {
  return !first || first === "pending" ? "unknown" : first === attempt ? "first" : "later";
}
export function nextClassicAddEpisode(
  current: ClassicAddEpisode | undefined, eligible: boolean, changedBoard: boolean,
  id = localId,
): ClassicAddEpisode | undefined {
  return !eligible ? undefined : current && !changedBoard ? current : {id: id(), shown: false};
}

type Proof = { attempt: string; board: readonly number[]; committed: boolean };
type Captured = { id: string; proof: Proof; present: boolean };
/** A later Undo may be saved after an earlier Add write fails. Its snapshot
 * must not publish success for an addition absent from both saved history
 * and current board. Captured proof objects are shared by queued writes so
 * a successful earlier write remains authoritative even after Undo.
 */
export class ClassicAddProofs {
  private pending = new Map<string, Proof>();
  stage(event: AnalyticsEvent, attempt: string, board: readonly number[]) {
    this.pending.set(event.id, {attempt, board, committed: false});
  }
  capture(events: readonly AnalyticsEvent[], attempt: string | undefined, game: Session | undefined): Captured[] {
    const ids = new Set(events.map(e => e.id));
    // Dropped bounded-journal entries need no new proof. Already queued
    // writes retain their own references independently of this map.
    for (const id of this.pending.keys()) if (!ids.has(id)) this.pending.delete(id);
    const captured: Captured[] = [];
    for (const event of events) {
      const proof = this.pending.get(event.id);
      if (!proof) continue;
      const present = attempt === proof.attempt && !!game &&
        (game.current.board === proof.board || game.history.some(s => s.board === proof.board));
      captured.push({id: event.id, proof, present});
    }
    return captured;
  }
  excluded(captured: readonly Captured[]): Set<string> {
    return new Set(captured.filter(c => !c.present && !c.proof.committed).map(c => c.id));
  }
  acknowledge(captured: readonly Captured[], excluded: ReadonlySet<string>) {
    for (const c of captured) {
      if (!excluded.has(c.id)) c.proof.committed = true;
      if (this.pending.get(c.id) === c.proof) this.pending.delete(c.id);
    }
  }
}
