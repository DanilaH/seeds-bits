# Семечки — project decisions

## 29 November — owner package51

[№51](https://github.com/DanilaH/seeds-bits/issues/51), explicitly assigned by owner: preserve2sessions/10active minutes/result/max2launches/30days; distinguish persisted24h preparation backoff from launch budget, durable launch reservation, callback/lifecycle recovery, channel guard and honest diagnostics. Existing UI/rules/ads policy/saves remain. [Contract and release gates](research/review51-2026-11-29/README.md). One signed preview12114; no publication/merge.

## 28 November — owner package50, final tutorial

[№50](https://github.com/DanilaH/seeds-bits/issues/50) approves the real book-v1-1 contextual entry for the production candidate, superseding the20November preview-only flag decision. The default product route is ON; explicit0 remains legacy QA only and release configuration rejects it. Stored/uncertain profiles keep their former protected entry. The six-step Learn course is voluntary, uses the common board/HUD/tools/status/Core Feel and restores the real game/menu without rewards. Preserve12112/№45–49 and all six paused experiments; no publication or release signing. [Scenarios/verification limits](research/tutorial-final-2026-11-28/README.md).

Recorded 13 November 2026. This is the working project baseline, not proof of publication or approval of every research idea. Inspect actual HEAD and later owner instructions before implementation.

## Source, platform and release baseline

- Repository: `DanilaH/seeds-bits`; current working branch: `feat/monetization-assists-20261113`. Verified ordinary-game base before the 14 November UI pass: `a6aa3f4c80a2642ff8c4696a94f7677a5810872e`; UI runtime change: `15c9464fdc939098fbefbfc07eb12a9153701999`, acceptance source: `dda69c667bc39257de5ff986e7c8863ac963a274`. Historical prepared-store branch: `release/rustore-1.1.2`, documentation baseline `24ae94ffbe4a2652b8e3ce410c6e15d74ef251d9`.
- Runtime accepted at `c6c99ce192c6e0c1ae992a65e8c26b446199e19d`; release build source `ecc3c399a6062d59d71da83179c4ae09cb33ac9c`. The subsequent baseline commit records signed APK evidence, not a new runtime.
- TypeScript + Vite + DOM/CSS/SVG, Capacitor native bridges; no React or Phaser. Android/RuStore is the current production target. Web/Yandex prototype and iOS scaffold are separate, not evidence of completed platform releases.
- Owner decision, 22 November 2026: the Android game opens in portrait. The Android generator declares the application as a game and sets the portrait orientation on the launcher activity. The browser build remains responsive.
- Owner decision, 22 November 2026: the Android game WebView uses 100% text zoom at every system font size. Android owns the text size in its permission dialogs and notifications.
- Prepared APK: 1.1.2 / 1102101, package `com.seedsbits.game`, production ads/analytics configuration. Exact artifact and verification limits: [release evidence](releases/1.1.2/README.md). Preview package `com.seedsbits.game.preview` and quarantined QA versions must remain separate.
- Last explicit owner correction: not published/submitted to RuStore. A prepared APK or store media does not establish submission. Recheck if a task depends on current store status.
- Store assets belong in [`DanilaH/design/seeds-bits/rustore`](https://github.com/DanilaH/design/tree/main/seeds-bits/rustore); other stores get sibling folders inside the project. Do not recreate the old flat layout.

## Accepted behavior to preserve

**Latest owner decision:** pause the newly tested monetization products and lab modes after QA 11814. Current delivery is baseline, with earned stock retained but assistant UI/guidance dormant; common correctness/layout fixes remain. See [current pause policy](help-pause-2026-11-13.md). This supersedes the earlier all-features QA delivery.

- Classic uses random deals and three saved difficulty steps. The ordinary/default step retains the previous 28-digit composition; legacy games and the first traditional deal remain supported. The result has one row: easier / another game / harder, with distinct colors and disabled limits. See [difficulty decisions](classic-difficulty-2026-11-12/README.md).
- Native banner requests a compact creative up to 50 dp. Use actual SDK/WebView geometry, apply the system inset once, and preserve playable space and visible actions. Never crop a taller creative to pretend it is compact. See [banner acceptance](banner-layout-2026-11-12/README.md).
- Result statistics use three aligned columns. The classic finish has a short cleared-board/seed composition; next actions are available immediately and adapt to small screens and enlarged text. See [result acceptance](classic-result-2026-11-13/README.md) and [UI acceptance](ui-fixes-2026-11-12/README.md).
- Saved hints, game/Undo history, notebook/daily progress, jars, medals and existing migrations are authoritative project state. Preserve existing saved opt-outs. Do not infer permission for a new economy or difficulty director from kit research.
- Rewards and one-time feedback follow successful durable commits. SDK reward eligibility, saved reward, presentation and analytics are different facts. No-fill, close, repeat callbacks, resume and save failure need their own behavior; an animation is not the source of truth.

## Separate kit revisions

Guidance snapshot SHA: `aab9dc8e06bf1b487da9b3a5e67444975e7c8ac0` (exact checkout, reviewed 14 November 2026; previously `1f286e6e98cafee6679a1a0a13519c7bcded97a5`).

The four local [kit guides](kit-guidance/TASK_ROUTER.md) were reviewed against a temporary guidance-only generation from that exact checkout and copied after diff review. Existing project instructions were preserved; guidance:adopt was not rerun. All external kit links in them use the same SHA. They replace the obsolete `e2382670fbd5c2aa76462fea688c60de2b067392` guidance from the separate historical `chore/adopt-kit-agent-guidance-2026-11-12` branch; that branch was not merged wholesale.

Runtime pins are per module, recorded in [source provenance](../src/vendor/mini-games-kit/README.md). The original [value-transfer.ts](../src/vendor/mini-games-kit/value-transfer.ts) remains at `a9325265e87583a4872cf6a158e1e881a0d7508e`, SHA256 `601cb5c0cae59b0f02d9f065b940faed5743c4477498dd48bf167f647456fed6`. The subsequent owner-approved owned-dom-motion extraction uses `0d5638e8d2146d3d8906e4936ccfa6ec1eeab7d7`; see the separate extraction decision below. The preceding UI guidance adoption did not change runtime. There is no direct npm kit dependency; lockfile and native SDKs remain unchanged.

Optional commercial research SHA: `6bff183070f6feecad3f561d268145a8500fbb1b`, [draft PR #30](https://github.com/DanilaH/mini-games-kit/pull/30), still open/draft when checked on 13 November. It is routed separately through [COMMERCIAL_RESEARCH.md](COMMERCIAL_RESEARCH.md), without mixing draft links into the four generated stable guides. Accepting its methodology does not mean its hypotheses have been implemented or measured in this game.

Adoption matrix:

| Area | Decision | Boundary |
| --- | --- | --- |
| Task/reference/feedback guides | REUSE | Stable guidance SHA, project rules preserved |
| Commercial research | REUSE methodology | Separate draft SHA; one concrete question/experiment per task |
| Value transfer | Existing REUSE | Existing vendored runtime retained |
| Owned DOM motion | EXTRACTED | Owner-approved shared primitive, unchanged pinned Seeds consumption; game policy stays local |
| Native banner, durable rewards, hints, balance | LOCAL POLICY | Reuse compatible contracts only after source/API review |
| Android/Phaser or Yandex bootstrap | NOT APPLICABLE | Existing DOM/Capacitor game; no runtime migration |

## Monetization and evidence boundaries

The current native code already reports impression revenue through [SeedsAdRevenue.java](../native/android/SeedsAdRevenue.java), called for banner/interstitial/rewarded impressions by [SeedsMonetizationPlugin.java](../native/android/SeedsMonetizationPlugin.java). Invalid/missing ILRD is not replaced with invented zero revenue. Test mode and empty analytics key skip reporting. Presence of this code does not prove live dashboard arrival.

Yandex Ads SDK synchronization and AppMetrica revenue-source selection are dashboard configuration. Before changing them, check the actual app/account and existing manual reporting to avoid counting the same impression twice. No dashboard settings were changed or verified by this adoption.

Technical checks, offline emulators, recorded fixtures and SDK doubles do not prove human feel, commercial uplift, live fill, actual payout or store status. Existing signed APK remains the delivered artifact; no new APK is needed for these documentation-only changes.

## UI profile — 14 November 2026

- Ordinary baseline: field → three tools (Отмена / Подсказка / Добавить); jar and mode in the header; secondary navigation in the existing sheet. Six product flags stay false; progress, stock and entitlements remain authoritative.
- Existing DOM/CSS/SVG tokens in style.css and ui-polish.css define the soft paper/grid style, light/dark roles, selected/hinted/error states, line icons and typography. No new theme or UI runtime.
- Press changes the visual child/color, never the actual hit target; activation remains on click, and cancel/scroll clears contact. Cell nodes and separate digit slots persist.
- Selection uses the current state and short color transitions; decorative effects must have an owner and release stale effects on new input/navigation/background. The short choose() busy gate protects erase/index remapping and remains.
- Existing local timings: press 80–90 ms, color 120 ms, selection 120 ms, error 160 ms, row collapse 170 ms, result ≤500 ms. Reduced motion retains the static state and available actions. No count-up gates statistics or Continue.
- Reward grant → durable save → acknowledgement → separately saved hint reveal remain distinct. No reward/economy/ad-cadence change. QA uses test ads and empty analytics keys.
- Applied routes: UI Motion Recipes and Stable Progress UI, with UX & Art System as the component/style contract. Exact rules and observed acceptance are recorded in the UI pass report; browser evidence is not phone feel or commercial evidence.

UI pass details and delivery limit: [14 November acceptance](ui-motion-2026-11-14.md). The QA private key used by 11815 is unavailable in the current workspace and found archives; an unsigned payload is not an installable update. Do not silently substitute another certificate or ask the owner to erase app data.

## Owned DOM motion extraction — 14 November 2026

Owner explicitly approved transfer to kit after reviewing the single-consumer candidate. Shared source is [owned-dom-motion.ts](../src/vendor/mini-games-kit/owned-dom-motion.ts), pinned unchanged at `0d5638e8d2146d3d8906e4936ccfa6ec1eeab7d7` (SHA256 `b6802555790032dec22416c88b3453b0a6887e225be8a1819b805f6f6a18e234`). The existing value-transfer and guidance pins stay unchanged.

main.ts delegates generic property ownership, visible-value handoff and cancellation to OwnedDomMotion. A small Seeds-only map retains selected/hinted reconciliation. Host policy owns duration/easing, reduced motion, pause/visibility, final CSS classes, input guards and durable state. Shared completion callbacks are unused here; they never authorize rewards.

The shared module deliberately fixes shorthand/longhand overlap with var() through CSSOM property expansion, validates replace-only compositing and explicit keyframes, and uses the target document's constructors. KIT IMPACT: EXTRACTED. [Kit PR #33](https://github.com/DanilaH/mini-games-kit/pull/33) is merged; source pin is an ancestor of main `e04a3fe87ca93d506e01df4acc5afe690408cefa`. Kit passed 219 unit and 8 browser contracts. Seeds consumer source `322644f075122a7a16ea04aaa2cd6e5178a800ae` passed browser input/lifecycle and offline Android 35 upgrade/fresh/lifecycle acceptance. [Evidence and limits](owned-dom-motion-2026-11-14.md). Seeds is the one demonstrated real consumer; this is the owner's explicit exception to waiting for a second consumer. No product flag, save schema, ad cadence or economy changes.

## 20 November — first-session phone playtest

По прямому заданию владельца PR #9 переносит собственный первый сеанс в тестовый runtime поверх PR #8: только чистый профиль, настоящая `book-v1-1`, добровольный переход к задаче 2. Флаг `VITE_SEEDS_FIRST_SESSION=1` включён в отдельной сборке для плейтеста; default/public маршрут не переключался. Существующие и неопределённые профили сохраняют прежний вход. Исправлены первая читаемая команда курса, легальные партнёры, объяснение обязательного пропуска до хода/согласование с лампочкой и дата архивной задачи. Шесть приостановленных экспериментов и правила/экономика остаются по прежнему решению. [Приёмка и границы](research/first-session-2026-11-20/implementation/ACCEPTANCE.md). Новый UX ещё не является принятым результатом телефонного плейтеста или доказанным улучшением удержания.

## 25 ноября 2026 · Меню, тетради и реклама

Решение по [№31](https://github.com/DanilaH/seeds-bits/issues/31) заменяет прежние действия «Легче», «Сложнее» и повторный старт из результата Классики. Одна CTA «В меню», четыре сложности доступны при запуске новой Классики. Баннер сохраняет view и резерв на игровых и обычных навигационных экранах. Реальные модальные окна, фон и fullscreen скрывают view. Действует существующий общий интервал показа. [Контракт и область проверок](research/menu-package-2026-11-25/README.md).

## Owner playtest follow-up · 26 November 2026

- The first field entry after each application launch is protected from interstitials. Further transitions use the existing shared advertising gate.
- Classic results offer Next, which opens the difficulty chooser before the new-game interstitial, and a separate Home button. Daily results also have an explicit Home button.
- Results fit the supported portrait viewport at the app's fixed 100% text scale. Daily medal progress belongs on the illustrated result sheet.
- A completed notebook, Classic and daily use visible bounded celebrations with the existing sound/vibration settings and lifecycle cancellation.
- No-pair states expose a prominent contextual Add or Restart action and Undo when available. Solver recovery actions use the same visible card.
- With no resumable session, Home keeps its illustrated object and offers New Classic with a difficulty choice. Today's untouched daily receives a periodic calendar nudge until first entry.

## Owner UI correction · 26 November 2026

The owner requests consistent control/panel geometry and padding, readable notebook labels, a visible synchronized ground shadow and removal of the notebook filter. Main/Themes and numbered ranges remain. Text must fit the safe area of the illustration, not merely its outer button. See [UI audit](research/ui-audit-2026-11-26/README.md).

The owner separately authorizes subtle geometric reachability when selecting a number: the first occupied number on each clear ray plus reading-order neighbours, regardless of value. This free visual state spends no stock, makes no winning-pair promise and leaves all six paused assistance experiments disabled. It is suppressed in the scripted tutorial. No progression/reward/save contract changes are authorized by this addition.

## Quiet Table polish #43 / reach classification #44 · 26 November 2026

The owner preserves Variant A and requests local geometry/density fixes across the existing screens; no dashboard or new art direction. System bars follow the saved in-game theme without changing the banner slot or hiding navigation. Jar counts, IDs, rewards and details remain available; visible duplicates may move into existing details. Daily archive becomes a colored secondary button; Home remains primary.

Reachability remains the exact existing geometric set. Existing checkPair supplies valid/invalid classification: soft green with solid edge versus soft red with dashed edge and localized accessible descriptions. Unreachable cells remain neutral. Hint/budget/save/rules and all six paused experiments remain unchanged. See [package and acceptance](research/quiet-polish-2026-11-26/README.md).

## 27 November · visual residue audit after12107

The owner requests an audit and immediate repair of remaining previous-skin surfaces, starting with the common background under the collection tabs. Remove confirmed redundant wrappers and unmapped decoration; preserve Quiet Table, meaningful selected/progress/error states, layout/input, saved rights and ad policy. Verify computed CSS and comparable real frames, including rare earned medals and recovery states. See [audit](research/style-residue-2026-11-27/README.md).

## 26 November · technical stability #45

The owner requests continuation of PR40 on `feat/quiet-table-20261126`, with accepted Quiet Table art/reach classification, preserved Core Feel, content pins, rights, economy and all six paused experiments. The implementation distinguishes optimistic field input from durable acknowledgement: pending is explicit in the existing status rail, an old queued write cannot acknowledge a later move, and a failed write uses the existing recovery controls. Twelve same-turn moves remain accepted. Reload/process-death acceptance after a commit retains the exact board/history; reload while explicitly pending may restore the previous committed state. Rewards/one-time milestones retain their existing durable authority.

A new Classic is published after its full candidate commits; its test barrier is the new saved attempt, not the visibility of an old result. Native banner continuity uses rendered geometry after layout/preDraw, a per-draw movement check, actual creative pixels and a raw recording. SDK readiness for a fullscreen is independent of banner readiness. These are technical acceptance decisions under [#45](https://github.com/DanilaH/seeds-bits/issues/45), not a new ad cadence or a redesign. [Evidence and limits](research/stability-2026-11-26/README.md).

## 27 November — owner visual/notification package №48

Owner instruction and [issue48 additions VA09–13](https://github.com/DanilaH/seeds-bits/issues/48#issuecomment-7218627968) supersede earlier reminder-settings and guarded-settings policies. Ordinary Settings retains the same native banner/view/request. Only genuine modal/confirm/privacy/external/background/FTUE exceptions hide it. No ad cadence change.

Remove in-game notification controls and result CTA. Inexact local reminders use12:30/19:00 (implementation choices for lunch/evening); any real daily foreground/entry suppresses both, including Classic/notebooks, and clears old posts. Android permission/channel and legacy explicit opt-out remain authoritative. One durable recorded permission request after the first successful meaningful result, after its reward scene, without competing review/ad. No repeated automatic prompt, push server/token or exact-alarm permission. Legacy custom time is preserved as historical data and no longer selects delivery time.

Restore expressive finite jar spill from internal12106 reference with owned cancellation, proportional internal glass volume and durable old→full→new presentation. No new reward authority, currencies/content or reactivation of the six paused experiments. All VA01–13 are in scope; phone/live acceptance remains distinct from project CI.
