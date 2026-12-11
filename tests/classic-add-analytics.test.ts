import { describe, expect, it } from "vitest";
import { ClassicAddProofs, classicAttemptKind, nextClassicAddEpisode, readClassicAddEpisode } from "../src/classic-add-analytics";
import { enqueueAnalytics } from "../src/analytics";
import { fresh, metadata, readProgress, serializeProgress, startAttempt } from "../src/progress";
import { addNumbers, commit, newSession, undo } from "../src/core";

describe("issue54 Classic Add telemetry", () => {
  it("keeps an episode across redraw/reload, creates a new one only on a changed eligible board", () => {
    const a = nextClassicAddEpisode(undefined, true, false, () => "one")!;
    a.shown = true;
    expect(nextClassicAddEpisode(a, true, false)).toBe(a);
    expect(readClassicAddEpisode(JSON.parse(JSON.stringify(a)))).toEqual(a);
    expect(nextClassicAddEpisode(a, true, true, () => "two")).toEqual({id:"two",shown:false});
    expect(nextClassicAddEpisode(a, false, true)).toBeUndefined();
    expect(readClassicAddEpisode({id:"one", shown:"yes"})).toBeUndefined();
  });
  it("keeps first Classic provenance independent of attempts and old profiles unknown", () => {
    const p = fresh(), m = metadata(p), first = m.attempts.classic.id;
    expect(classicAttemptKind(m.classicFirstAttempt, first)).toBe("unknown");
    m.classicFirstAttempt = first;
    m.attempts.classic.classicAdd = {id:"one", shown:true};
    const restored = readProgress(serializeProgress(p));
    expect(metadata(restored).attempts.classic.classicAdd).toEqual({id:"one",shown:true});
    expect(classicAttemptKind(metadata(restored).classicFirstAttempt, first)).toBe("first");
    startAttempt(restored,"classic");
    expect(classicAttemptKind(metadata(restored).classicFirstAttempt, metadata(restored).attempts.classic.id)).toBe("later");
    expect(metadata(restored).attempts.classic.classicAdd).toBeUndefined();
  });
  it("keeps the new event names in the durable journal through serialization", () => {
    const p = fresh();
    for(const name of ["classic_add_available","classic_add_prompt_shown","classic_add_success"]) enqueueAnalytics(metadata(p), name, {attempt:"a",episode:"e"});
    expect(metadata(readProgress(serializeProgress(p))).analytics).toEqual(metadata(p).analytics);
  });
  function fixture() {
    const before = newSession();
    before.current.board = [1,2,3,4,1,2,3,4,2];
    const after = commit(before, addNumbers(before.current.board), "add", 0);
    const event = enqueueAnalytics({}, "classic_add_success", {attempt:"a"});
    const gate = new ClassicAddProofs();
    gate.stage(event, "a", after.current.board);
    return {before,after,event,gate};
  }
  it("cannot publish a rolled-back Add when the earlier write fails", () => {
    const {after,event,gate} = fixture();
    const original = gate.capture([event],"a",after);
    const rolledBack = gate.capture([event],"a",undo(after));
    expect(gate.excluded(original).size).toBe(0);
    // No acknowledge for a failed original write.
    expect([...gate.excluded(rolledBack)]).toEqual([event.id]);
  });
  it("a previously durable Add remains a success even after Undo in a queued save", () => {
    const {after,event,gate} = fixture();
    const original = gate.capture([event],"a",after);
    const rolledBack = gate.capture([event],"a",undo(after));
    gate.acknowledge(original, gate.excluded(original));
    expect(gate.excluded(rolledBack).size).toBe(0);
  });
  it("a later committed board retains the accepted Add in history, but unrelated attempts do not", () => {
    const {after,event,gate} = fixture();
    const next = commit(after, [...after.current.board], "pair", 0);
    expect(gate.excluded(gate.capture([event],"a",next)).size).toBe(0);
    expect([...gate.excluded(gate.capture([event],"b",next))]).toEqual([event.id]);
  });
});
