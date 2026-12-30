// Run after npm run build. The native transport is a recording double. Every
// request is intercepted, including scripts, so no analytics can leave the test.
import assert from "node:assert/strict";
import { readFile } from "node:fs/promises";
import { resolve, sep, extname } from "node:path";
import { chromium } from "@playwright/test";

const dist = resolve("dist");
const browser = await chromium.launch({
  executablePath: process.env.SEEDS_CHROMIUM,
});
async function scenario(fault) {
  const context = await browser.newContext({
    viewport: { width: 360, height: 640 },
    isMobile: true,
    hasTouch: true,
    locale: "ru-RU",
    serviceWorkers: "block",
  });
  try {
    const page = await context.newPage();
    page.setDefaultTimeout(8000);
    const errors = [];
    page.on("pageerror", (error) => errors.push(error.message));
    await context.route("**/*", async (route) => {
      const url = new URL(route.request().url());
      const path = resolve(
        dist,
        "." + (url.pathname === "/" ? "/index.html" : url.pathname),
      );
      if (url.origin !== "https://localhost" || !path.startsWith(dist + sep))
        return route.abort();
      if (/\/assets\/index-.*\.js$/.test(url.pathname)) {
        if (fault === "missing") return route.abort();
        if (fault === "syntax")
          return route.fulfill({
            contentType: "application/javascript",
            body: "invalid syntax here;",
          });
        if (fault === "rejection")
          return route.fulfill({
            contentType: "application/javascript",
            body: 'Promise.reject(new TypeError("private detail"))',
          });
      }
      const body = await readFile(path).catch(() => null);
      if (!body) return route.abort();
      const contentType = {
        ".html": "text/html",
        ".js": "application/javascript",
        ".css": "text/css",
      }[extname(path)];
      await route.fulfill({ body, contentType });
    });
    await page.addInitScript((fault) => {
      window.marks = [];
      if (fault !== "web")
        window.Capacitor = {
          getPlatform: () => "android",
          nativePromise(plugin, method, fields) {
            if (fault === "broken") throw Error("bridge unavailable");
            if (fault === "rejected") return Promise.reject(Error("no SDK"));
            if (plugin === "SeedsStartup" && method === "mark")
              window.marks.push(fields);
            return Promise.resolve();
          },
        };
      if (fault === "legacy") {
        Object.defineProperty(crypto, "randomUUID", { value: undefined });
        const supports = CSS.supports.bind(CSS);
        CSS.supports = (...args) => args[1] !== "1cqw" && supports(...args);
        delete Object.hasOwn;
        delete Promise.allSettled;
        delete Array.prototype.at;
        delete String.prototype.replaceAll;
        delete Element.prototype.replaceChildren;
        delete Element.prototype.getAnimations;
        delete window.structuredClone;
      }
    }, fault);
    await page.goto("https://localhost/");
    const marks = () => page.evaluate(() => window.marks);
    const waitFor = (stage) =>
      page.waitForFunction(
        (s) => window.marks.some((m) => m.stage === s),
        stage,
      );
    const failure = {
      missing: "script_load",
      syntax: "syntax",
      rejection: "type",
    }[fault];
    if (failure) {
      await waitFor("error");
      const signals = await marks();
      assert.equal(signals[0].stage, "js");
      const code = signals.find((s) => s.stage === "error").detail;
      assert.equal(code.split("@")[0], failure);
      if (fault === "rejection") assert.match(code, /^type@\d+:\d+$/);
      assert(!JSON.stringify(signals).includes("private detail"));
      assert(!signals.some((s) => s.stage === "ready"));
      return;
    }
    const recording = fault === "legacy" || fault === "normal";
    if (recording) await waitFor("board");
    const button = (i) => page.locator('#board button[data-index="' + i + '"]');
    await button(4).waitFor({ state: "visible" });
    assert.equal(await page.locator("#board button[data-index]").count(), 8);
    await button(4).tap();
    await button(5).tap();
    await page.waitForFunction(
      () => document.querySelector("#remaining")?.innerText === "6",
    );
    if (recording) {
      const signals = await marks();
      assert.deepEqual(
        signals.filter((m) => m.stage !== "phase").map((m) => m.stage),
        ["js", "ready", "board", "tap"],
      );
      assert.equal(
        signals[0].detail,
        fault === "legacy" ? "random_values" : "native",
      );
      assert.equal(
        signals.find((s) => s.stage === "ready").detail,
        "board_normal",
      );
      assert.match(
        signals.find((s) => s.detail === "modules").launch,
        /^[a-f0-9-]{36}$/,
      );
      await page.waitForFunction(
        () =>
          JSON.parse(localStorage.getItem("seeds-bits.progress.v2"))
            ?.sessions?.["book-v1-1"]?.packedHistory?.length,
      );
      await page.reload();
      await waitFor("ready");
      const restored = await marks();
      assert.equal(
        restored.find((s) => s.stage === "ready").detail,
        "home_normal",
      );
      assert(!restored.some((s) => s.stage === "board"));
      await page.locator("#resume").click();
      await waitFor("board");
      assert.equal(await page.locator("#remaining").innerText(), "6");
      assert.equal(
        (await marks()).filter((m) => m.stage === "ready").length,
        1,
      );
      if (fault === "legacy") {
        for (const [a, b] of [
          [8, 17],
          [9, 11],
          [7, 14],
        ]) {
          await button(a).tap();
          await button(b).tap();
          // Pair feedback briefly owns the live hit targets.
          await page.waitForTimeout(400);
        }
        await page.locator("#win").waitFor({ state: "visible" });
        await page.locator("#play-again").click();
        await page.waitForFunction(
          () => document.querySelector("#win")?.hidden,
        );
      }
    } else assert.deepEqual(await marks(), []);
    assert.deepEqual(errors, []);
  } finally {
    await context.close();
  }
}
try {
  for (const fault of [
    "normal",
    "legacy",
    "web",
    "broken",
    "rejected",
    "missing",
    "syntax",
    "rejection",
  ]) {
    await scenario(fault);
    console.log("PASS startup", fault);
  }
} finally {
  await browser.close();
}
