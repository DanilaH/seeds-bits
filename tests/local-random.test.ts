import { afterEach, describe, expect, it, vi } from "vitest";
import { localId, randomSeed } from "../src/local-random";

afterEach(() => {
  vi.unstubAllGlobals();
  vi.restoreAllMocks();
});

describe("WebView local IDs and seeds", () => {
  it("uses native randomUUID when available", () => {
    const value = "a08d88aa-569f-423b-b99f-68ca6c918b17";
    vi.stubGlobal("crypto", { randomUUID: () => value });
    expect(localId()).toBe(value);
  });

  const denied = () => {
    throw Error("unavailable");
  };
  for (const [state, method] of [
    ["missing", undefined],
    ["throwing", denied],
  ] as const) {
    it(`uses getRandomValues with a ${state} randomUUID method`, () => {
      vi.stubGlobal("crypto", {
        randomUUID: method,
        getRandomValues: (bytes: Uint8Array | Uint32Array) => bytes.fill(255),
      });
      expect(localId()).toBe("ffffffff-ffff-4fff-bfff-ffffffffffff");
      expect(randomSeed()).toBe(255);
    });
  }

  it("keeps module startup, attempts and saved event IDs working without Crypto", async () => {
    vi.stubGlobal("crypto", undefined);
    const { eventContext, enqueueAnalytics } = await import("../src/analytics");
    const { fresh, metadata, helpProfile, readProgress, serializeProgress } =
      await import("../src/progress");
    const p = fresh();
    const meta = metadata(p);
    const event = enqueueAnalytics(meta, "game_start");
    const launch = eventContext().launch;
    expect(event.data.launch).toBe(launch);
    const ids = [
      launch,
      event.id,
      meta.attempts.classic.id,
      helpProfile(p).install,
    ];
    expect(new Set(ids).size).toBe(ids.length);
    const restored = readProgress(serializeProgress(p));
    expect(metadata(restored).attempts.classic.id).toBe(ids[2]);
    expect(helpProfile(restored).install).toBe(ids[3]);
    expect(metadata(restored).analytics).toEqual([event]);
  });

  it("survives blocked methods and distinguishes same-launch IDs if the fallback RNG repeats", () => {
    vi.stubGlobal("crypto", { randomUUID: denied, getRandomValues: denied });
    vi.spyOn(Math, "random").mockReturnValue(0.5);
    const id = localId();
    expect(id).toMatch(
      /^[a-f0-9]{8}-[a-f0-9]{4}-4[a-f0-9]{3}-[89ab][a-f0-9]{3}-[a-f0-9]{12}$/,
    );
    expect(localId()).not.toBe(id);
    expect(randomSeed()).toBe(0x80000000);
  });
});
