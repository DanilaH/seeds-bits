import { test, expect } from "vitest";
import {
  mkdtempSync,
  mkdirSync,
  readFileSync,
  writeFileSync,
  cpSync,
  rmSync,
} from "node:fs";
import { tmpdir } from "node:os";
import { join, resolve } from "node:path";
import { spawnSync } from "node:child_process";
const script = resolve("scripts/configure-android.mjs");
function fixture(release = true, helpQa = false, version = "1.1.2") {
  const root = mkdtempSync(join(tmpdir(), "seeds-release-"));
  mkdirSync(join(root, "android/app"), { recursive: true });
  const tar = spawnSync("tar", [
    "--no-same-owner",
    "-xzf",
    resolve("node_modules/@capacitor/cli/assets/android-template.tar.gz"),
    "-C",
    join(root, "android"),
  ]);
  if (tar.status) throw Error(String(tar.stderr));
  const file = join(root, "android/app/build.gradle"),
    app = release ? "com.seedsbits.game" : helpQa ? "com.seedsbits.game.assistqa" : "com.seedsbits.game.preview";
  writeFileSync(
    file,
    readFileSync(file, "utf8").replace("com.getcapacitor.app", app),
  );
  cpSync("native", join(root, "native"), { recursive: true });
  // Freeze the test input independently of the evolving application release.
  writeFileSync(join(root, "package.json"), JSON.stringify({ ...JSON.parse(readFileSync("package.json", "utf8")), version }));
  mkdirSync(join(root,"src/i18n"),{recursive:true});
  cpSync("src/distribution-channels.json",join(root,"src/distribution-channels.json"));
  cpSync("src/i18n/launch-copy.json",join(root,"src/i18n/launch-copy.json"));
  return root;
}
const env = {
  ...process.env,
  SEEDS_HELP_QA: "",
  SEEDS_BUILD_FLAVOR: "release",
  REQUIRE_MOBILE_CONFIG: "true",
  ADS_MODE: "live",
  GITHUB_RUN_NUMBER: "7",
  APPMETRICA_API_KEY: "00000000-0000-0000-0000-000000000001",
  YANDEX_BANNER_AD_UNIT_ID: "R-M-1-1",
  YANDEX_INTERSTITIAL_AD_UNIT_ID: "R-M-1-2",
  YANDEX_REWARDED_AD_UNIT_ID: "R-M-1-3",
};
test("store configuration keeps live IDs, correct namespace and branding and is repeatable", () => {
  const root = fixture();
  try {
    for (let n = 0; n < 2; n++) {
      const r = spawnSync("node", [script], {
        cwd: root,
        env,
        encoding: "utf8",
      });
      expect(r.status, r.stderr).toBe(0);
    }
    const read = (p: string) => readFileSync(join(root, p), "utf8");
    expect(read("android/app/build.gradle")).toContain("versionCode 1102007");
    expect(read("android/app/build.gradle")).toContain('versionName "1.1.2"');
    const gradle = read("android/app/build.gradle");
    expect(gradle).toContain("minifyEnabled true");
    expect(gradle).toContain("ru.rustore.sdk:review:10.5.2");
    expect(
      read("android/build.gradle").match(/maven-rustore-exposed/g),
    ).toHaveLength(2);
    expect(gradle).toContain("shrinkResources true");
    expect(gradle).toContain("proguard-android-optimize.txt");
    expect(read("android/app/proguard-rules.pro")).toContain(
      "SeedsMonetizationPlugin",
    );
    expect(
      read(
        "android/app/src/main/java/com/seedsbits/game/SeedsMonetizationPlugin.java",
      ),
    ).toContain("package com.seedsbits.game;");
    const java = "android/app/src/main/java/com/seedsbits/game/";
    expect(read(java + "SeedsStartup.java")).toContain("package com.seedsbits.game;");
    expect(read(java + "SeedsStartupPlugin.java")).toContain("package com.seedsbits.game;");
    expect(read(java + "MainActivity.java")).toContain("registerPlugin(SeedsStartupPlugin.class)");
    expect(read("android/app/proguard-rules.pro")).toContain("SeedsStartupPlugin");
    const manifest = read("android/app/src/main/AndroidManifest.xml");
    expect(manifest).toContain('android:allowBackup="false"');
    expect(manifest).toContain("POST_NOTIFICATIONS");
    expect(manifest).toContain("SeedsDailyReminder");
    expect(manifest).not.toContain("SCHEDULE_EXACT_ALARM");
    expect(manifest.match(/android:usesCleartextTraffic=/g)).toHaveLength(1);
    const xml = read("android/app/src/main/res/values/seeds-services.xml");
    expect(xml).toContain('name="ads_test_mode">false');
    expect(xml).toContain(
      'name="analytics_channel" translatable="false">release',
    );
    expect(xml).toContain(env.APPMETRICA_API_KEY);
    expect(xml).not.toContain("demo-");
    expect(read("android/app/src/main/res/values/styles.xml")).toContain(
      'name="windowSplashScreenAnimatedIcon">@drawable/adaptive_art</item>',
    );
    const res = "android/app/src/main/res";
    const art = (file: string) => readFileSync(join(root, "native/android/branding", file));
    expect(art("launcher-art.png").equals(readFileSync("store/icon-512.png"))).toBe(true);
    for (const [density, size] of Object.entries({
      mdpi: 48, hdpi: 72, xhdpi: 96, xxhdpi: 144, xxxhdpi: 192,
    })) {
      for (const name of ["ic_launcher", "ic_launcher_round"]) {
        const png = readFileSync(join(root, res, "mipmap-" + density, name + ".png"));
        expect(png.equals(art("icon-" + size + ".png"))).toBe(true);
        expect([png.readUInt32BE(16), png.readUInt32BE(20)]).toEqual([size, size]);
      }
    }
    for (const name of ["adaptive", "launcher"]) {
      const image = readFileSync(join(root, res, "drawable", name + "_art.webp"));
      expect(image.equals(art(name + "-art.webp"))).toBe(true);
    }
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});
test("preview cannot silently send QA events to the release counter", () => {
  const root = fixture(false);
  try {
    const qaKey = "00000000-0000-0000-0000-000000000002";
    for (const key of ["", qaKey]) {
      const r = spawnSync("node", [script], {
        cwd: root,
        encoding: "utf8",
        env: {
          ...env,
          SEEDS_BUILD_FLAVOR: "preview",
          ADS_MODE: "test",
          APPMETRICA_QA_API_KEY: key,
        },
      });
      expect(r.status, r.stderr).toBe(0);
      const xml = readFileSync(
        join(root, "android/app/src/main/res/values/seeds-services.xml"),
        "utf8",
      );
      expect(xml).not.toContain(env.APPMETRICA_API_KEY);
      expect(xml).toContain(
        'name="analytics_channel" translatable="false">preview',
      );
      expect(xml).toContain(
        `name="appmetrica_api_key" translatable="false">${key}</string>`,
      );
    }
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});
test("store configuration rejects demo mode and missing production IDs", () => {
  const root = fixture();
  try {
    expect(
      spawnSync("node", [script], {
        cwd: root,
        env: { ...env, ADS_MODE: "test" },
      }).status,
    ).not.toBe(0);
    expect(
      spawnSync("node", [script], {
        cwd: root,
        env: { ...env, YANDEX_REWARDED_AD_UNIT_ID: "" },
      }).status,
    ).not.toBe(0);
  } finally {
    rmSync(root, { recursive: true, force: true });
  }
});

test("assistance QA has its own namespace and no analytics key", () => {
  const root = fixture(false, true);
  try {
    const r = spawnSync("node", [script], {cwd:root,encoding:"utf8",env:{...env,SEEDS_HELP_QA:"1",SEEDS_BUILD_FLAVOR:"preview",ADS_MODE:"test",APPMETRICA_QA_API_KEY:""}});
    expect(r.status,r.stderr).toBe(0);
    const source = readFileSync(join(root,"android/app/src/main/java/com/seedsbits/game/assistqa/SeedsMonetizationPlugin.java"),"utf8");
    expect(source).toContain("package com.seedsbits.game.assistqa;");
    const xml = readFileSync(join(root,"android/app/src/main/res/values/seeds-services.xml"),"utf8");
    expect(xml).toContain('name="appmetrica_api_key" translatable="false"></string>');
    expect(xml).toContain('name="ads_test_mode">true');
  } finally {rmSync(root,{recursive:true,force:true});}
});

// Independent release example: a later product version must not inherit the old code.
test("release 1.1.4 uses monotonic version code and the supplied version name", () => {
  const root = fixture(true, false, "1.1.4");
  try {
    const result = spawnSync("node", [script], {cwd: root, env, encoding: "utf8"});
    expect(result.status, result.stderr).toBe(0);
    const gradle = readFileSync(join(root, "android/app/build.gradle"), "utf8");
    expect(gradle).toContain("versionCode 1104007");
    expect(gradle).toContain('versionName "1.1.4"');
  } finally { rmSync(root, { recursive: true, force: true }); }
});
