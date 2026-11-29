# №51 — RuStore review hardening, preview12114

Owner authorization: https://github.com/DanilaH/seeds-bits/issues/51 and direct task29November. Base021dcf0/runtime2790588/12113. No UI/rules/content/economy/ad-cadence changes. All six paused experiments remain off. Only seeds-bits CI is used; no publication or merge.

## Contract

- Eligibility stays2sessions/600000active ms, after durable completed result/reward, max2launch attempts with30days between reservations. Legacy attempts/lastReviewAt/reviewDone survive. New lastReviewPrepareAt persists a24h preparation backoff; prepare failure/cancellation does not spend a launch attempt.
- Lock precedes the first await. Preparation does not block input. Ready is rechecked against the same session, result/save/reward, lifecycle, ads and permission state. Durable reservation precedes launch; known cancellation/prelaunch refusal refunds only its reservation. Process death after reservation ACK is ambiguous and never silently refunds/retries.
- Native10s preparation deadline and240s ReviewInfo TTL; generation and token checks drop old/double callbacks. RuStore channel guard applies in JS/native; other/unknown stores do not request a RuStore review. SDK10.5.2 is unchanged. SDK error classification uses exception type identity (instanceof), which survives R8 renaming; getSimpleName is local logging only. Configuration snapshots are serialized on the UI thread behind a queued launch, with an explicit interleaving test.
- Missing launch callback: while the game Activity lacks foreground/window focus, never release gameplay/banner or close the SDK form by timer. After1.5s stable native game-window focus on return, native releases the orphaned operation. A launch that never leaves the game window is released after15s with that same focus evidence. JS polls native state, with one unresolved state RPC at a time, so lost bridge replies can recover. Cold boot has no persisted pause blocker.
- Limitation: complete loss of both reply and native-state transport has no reliable in-session safe signal. Do not invent one: remain blocked until native state is reachable or a cold boot; launch reservation persists. Focus recovery assumes the SDK's documented external review window. No fake window, rating button, reward, SDK cancellation, or forced Back/finish.
- Review telemetry: review_eligibility, review_prepare, review_request(stage=launch), review_flow(stage/status). Existing AppMetrica transport/context, no PII; finished/recovered is not submitted or shown. No review_submitted event. Error classes/statuses are sanitized; no raw SDK message sent to analytics.

## Checks and release boundaries

Actual Java plugin compiled against controlled Android/SDK doubles; JS timing/budget persistence unit tests; browser result/lifecycle/fault scenarios; full existing project regression and real SDK negative driver. The negative driver is QA-only, sets an eligible fixture and calls the actual pinned native SDK on the test device. It cannot prove a real published form or rating. Store APK comes from https://www.rustore.ru/download; actual SDK status and any ABI limitation are recorded, not assumed.

Production package expected com.seedsbits.game; historical production certificate SHA256ca2f9ae57a84bba5cc5b844aee65515a88bfde83fe3b5a85ae4d189b6cf8bfe1 from docs/releases/1.1.2/apk.json. Preview uses its distinct existing certificate. Current Console comparison is pending: browser reached sign-in; owner asked for registered package/fingerprint. Actual optimized production build/config checks run in project CI without release signing/publication. Real AppMetrica dashboard arrival is separate from transport invocation and event schema.

After publication, separate owner-authorized acceptance: published package+signature match Console, supported RuStore installed/account authorized, eligible saved result; observe actual form/dismissal/background/return/banner and genuine SDK callback. RuStore chooses whether to show; never infer a rating from callback success. This gate cannot be completed on an unpublished preview and does not authorize publication.

Exact source/run/artifact/APK SHA and verification results: [DELIVERY-12114.md](DELIVERY-12114.md). Remaining pre-publication Console/signature and post-publication real-form checks: [RELEASE_ACCEPTANCE.md](RELEASE_ACCEPTANCE.md). Physical phone, real form, submitted rating, live audience UNKNOWN. Native dispatch accepts all four diagnostic phases and rejects inferred review_submitted/review_shown events; AppMetrica dashboard arrival remains a separate check.

Official sources checked29November: https://www.rustore.ru/help/guides/sdk-reviews-ratings (flow/limits/unknown rating), https://www.rustore.ru/help/sdk/reviews-ratings/kotlin-java/10-5-2 (pinned API/errors), https://www.rustore.ru/help/guides/check-sign (package/certificate verification). No new Number Match/Number Tiles observations or SOURCE_FEATURES changes.

KIT IMPACT CANDIDATE: source-matched review lifecycle/fault harness may be reusable after independent native acceptance. Shared runtime/pins unchanged; no upstream extraction in this task.
