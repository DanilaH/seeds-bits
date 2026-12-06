# RuStore 1.1.4 (1104101) — 2026-12-06

Status: signed production candidate delivered to owner; not published. Working game source 12114 (cfa146c7160bcf3f6f38b05d5ee746a9f45fc194); exact build commit e85cb0d6bb2c748a8b32b04755b76e9a88f6b73c. Only version and release infrastructure changed; no new gameplay, paused experiments remain paused. Issue #53.

## APK

- Filename: seeds-1.1.4-1104101-rustore.apk; 6136727 bytes.
- Package com.seedsbits.game; versionName 1.1.4; versionCode 1104101; target SDK 36.
- SHA256 signed: 2302aa7fc3940ca70dfa548b850c5065b46fd85fbed30ccc9d0baefd73b213cf
- SHA256 unsigned: 52e907ec22728f2d513da897252bfbc50719a005904b0435466275974669bc2b
- Certificate SHA256: ca2f9ae57a84bba5cc5b844aee65515a88bfde83fe3b5a85ae4d189b6cf8bfe1 (same as 1102103; historical signed APK reproduced exactly from original unsigned artifact and existing private backup). Original private backup not modified or committed.
- Local apksigner v2/v3, one signer, zipalign 16 KB PASS; 627 non-META-INF entries and 20 web entries match unsigned APK byte-for-byte. No native shared libraries. Release package not debuggable; all four AppMetrica/Yandex service settings equal to previous RuStore production; release analytics, rustore channel, ads_test_mode=false, no dev hooks.
- [Exact build and native harnesses](https://github.com/DanilaH/seeds-bits/actions/runs/47644814844); release job PASS; [unsigned artifact](https://github.com/DanilaH/seeds-bits/actions/runs/47644814844/artifacts/15985009257).

## Acceptance

Initial full CI was not green: 200/201 unit tests passed, obsolete hardcoded 1.1.2 version fixture failed; browser setup skipped, so E2E could not start. Initial Android upgrade tests preserved data but resume locator expected Russian on English Home. Preserve failure evidence, not production regressions proven.

Test-only fixes: ff338ddf9f747b9f93a74c488c64b5a6fd7f92d2 (independent 1.1.2/1.1.4 version fixtures); 778c9947d3d5f6720ecb77b36055db8106cfe3d5 (locale-aware UI locator).
[Web/unit recheck](https://github.com/DanilaH/seeds-bits/actions/runs/47645452912): Android job success; web job in_progress at record time; unit PASS. [Exact artifact emulator recheck](https://github.com/DanilaH/seeds-bits/actions/runs/47645673650): both matrix jobs PASS. RuStore baseline exact 1102103 unsigned bytes (d15b88da4481779882397c16abfffa393e51a591f2986a8c843a7a089f203ee5); NashStore baseline rebuilt from historical 1103101 source, not claimed byte-identical. Same temporary CI signer on each baseline and candidate; actual release signer verified separately. All five acceptance checks true for both: retained classic/notebook/Undo/hints/wallet/settings, actual resume, real first task, durable first win, fresh win survives restart. Offline host guard. Legacy emulator-upgrade/baseline.json has obsolete descriptive version/source fields; use pinned artifact workflow and release114/acceptance.json as provenance, not those labels.
[RuStore device evidence](https://github.com/DanilaH/seeds-bits/actions/runs/47645673650/artifacts/15985903475); [NashStore evidence](https://github.com/DanilaH/seeds-bits/actions/runs/47645673650/artifacts/15986196150).

Public policy updated in main 91cc51caa5e60dd9bae76e8d6d8d795ae3ba2b43 (old and new reminder behavior distinguished; review diagnostic phases described). No application merge to main.

Physical device, Console acceptance, production ad delivery and analytics, real positive RuStore review: UNKNOWN. Owner should install over current store APK, check saves, start and finish play, verify ad behavior, then submit after CI green. Do not claim published or live acceptance. KIT IMPACT: REUSE. No adoption decisions changed.
