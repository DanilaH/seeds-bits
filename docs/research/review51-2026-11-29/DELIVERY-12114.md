# №51 · безопасный RuStore In-app Review · 12114

Задача от 29 ноября 2026. [Критерии/критерии RV01–03](https://github.com/DanilaH/seeds-bits/issues/51), [PR40](https://github.com/DanilaH/seeds-bits/pull/40). Финальный runtime **204145f4956d9f56b508eec05dae75db1cec103e**, проверяемый исходник **e63c00fb2d456a99fa4e1da533c02b4d72477e34**, база 021dcf0/runtime2790588/12113. В runtime входят разделение бюджета/подготовки, lifecycle recovery, native analytics allowlist, классификация SDK ошибок по типам вместо имён R8 и сериализация configuration snapshot на UI-потоке. e63c00f добавляет только пассивную QA-диагностику reboot; runtime не меняется. Финальный отчёт/реестр — документация, без нового runtime. Игра не публикуется, PR остаётся draft.

## Поведение

| Критерий | Реализация и проверка |
| --- | --- |
| RV01: не тратить попытку на подготовку | Сохранённый `lastReviewPrepareAt` ограничивает подготовку 24 часами. Неудачная/потерянная/отменённая подготовка не меняет `reviewAttempts/lastReviewAt`. Lock установлен перед первым await; подготовка оставляет ввод доступным. После ready перепроверяются та же партия/результат, durable save/reward, lifecycle, реклама и permission; перед launch сохраняется reservation. Доказанная отмена/нативный отказ **до** launch возвращает только свою reservation. Неопределённый исход после ACK сохраняет попытку и не запускается повторно. |
| Условия и старые данные | Те же 2 сессии, 600000 мс активной игры, результат после сохранения/награды, максимум 2 lifetime launch attempts с интервалом 30 дней. Старые attempts/lastReviewAt/reviewDone не сбрасываются. При повреждении нового необязательного поля удаляется только оно; ресурсы/прогресс/старый бюджет сохраняются. `exists` завершает автоматические запросы. |
| RV02: потерянные ответы | Native prepare deadline 10с, JS 11с, ReviewInfo TTL 240с. Generation/token исключают поздние и двойные ответы. При отсутствии launch callback форма не закрывается таймером. Пока нет foreground/focus игрового окна, игра/баннер остаются заблокированы. После устойчивого возвращения фокуса 1,5с native завершает осиротевшее ожидание; если окно вообще не открылось — после 15с и того же подтверждения фокуса. JS получает состояние через один незавершённый state RPC одновременно. |
| Reload/внешние окна | Configuration выполняется на UI-потоке после уже поставленного в очередь launch (проверенная controlled interleaving); возвращает активную native review и её token; новая WebView подключается к ней без второго launch и без второй reservation. Destroy завершает свою операцию и инвалидирует callbacks. Реклама и review имеют взаимные native blockers; JS проверяет permission/reward/ad state. Сохранено существующее исключение следующего interstitial при подготовке review. |
| RV03: честная диагностика | `review_eligibility`, `review_prepare`, прежние `review_request(stage=launch)`/`review_flow(stage/status)`, включая restore. `finished/recovered` означают завершение ожидания; `review_submitted/review_shown` и сведения о рейтинге не создаются. SDK error status классифицируется через instanceof закреплённых SDK типов и не зависит от R8 rename; getSimpleName остаётся только в локальном log. Sanitized status без PII; существующий transport/context AppMetrica. Actual native dispatch отдельно проверен для всех четырёх фаз; review_submitted/review_shown отбрасываются native allowlist. |
| Каналы/SDK | Native и JS выключают RuStore review для non-RuStore/unknown artifact channel. SDK **10.5.2** сохранён; manifest query поставляется его AAR (minSdk 23, приложение 24). [Проверка AAR и SHA256](evidence/sdk-inspection.json). Production CI проверяет `com.seedsbits.game`, `artifact_channel=rustore`, live config и отсутствие development bridge hooks. Для других каналов неподходящая форма не запрашивается. |

Код: [JS-политика](../../../src/main.ts), [bridge/тайм-ауты](../../../src/engagement.ts), [сохранения](../../../src/progress.ts), [native review](../../../native/android/SeedsEngagementPlugin.java), [native ad blocker](../../../native/android/SeedsMonetizationPlugin.java). UI, CSS, банки, баланс, правила, звуки, политика уведомлений/наград и частота рекламы не перерабатывались. Все предыдущие исправления 12113 и 6 paused experiments сохранены. Изменён только backend интеграции review и соответствующие guards/проверки.

## Подписанный APK

| Поле | Значение |
| --- | --- |
| Файл | `seeds-preview-12114-portrait.apk` |
| Package/версия | `com.seedsbits.game.preview`, **1.1.2 /12114** |
| Размер | **6 095 851** байт |
| SHA256 | `f17fac69bc5b94f99af95cd1d617ef097d6bd08222a8a316a2c4f7b9f068635b` |
| Сертификат | Прежний preview: `ee910b7ef7ed79fe27f15c26f8b70324133ac77c87d137a09c492e7b2bb7de30`, v2/v3 PASS |
| Конфигурация | firstSession=true/helpProfile=baseline/analytics=false; тестовая реклама |

[Подписанная сборка](https://github.com/DanilaH/seeds-bits/actions/runs/46297859699/artifacts/15324852008) · [неподписанный source-matched payload](https://github.com/DanilaH/seeds-bits/actions/runs/46297859699/artifacts/15325230232) · [signing job](https://github.com/DanilaH/seeds-bits/actions/runs/46297859699/job/141457140329). Обе скачанные ZIP сверены с GitHub digest. В APK все **630** non-META-INF файлов, включая 23 web assets, побайтно совпали с исходной release-сборкой CI. Source manifest подтверждает e63c00f/12114. [JSON проверки APK](evidence/apk-12114.json). Финальная поставка включает native analytics allowlist и заменяет промежуточный 12114 до выдачи владельцу. Выдаётся один APK; release signing и публикация не выполнялись.

## CI самого seeds-bits

Пересекающиеся наборы не суммируются. Все финальные результаты привязаны к e63c00f, SDK doubles и настоящий SDK разделены.

| Прогон | Результат |
| --- | --- |
| [Check/build](https://github.com/DanilaH/seeds-bits/actions/runs/46297864238), [push-вариант](https://github.com/DanilaH/seeds-bits/actions/runs/46297859672) | PASS: 201 unit + 2 model, 15 additional browser, **860 E2E**; web/Yandex builds, Android debug/native. Оба запуска SUCCESS. |
| [Functional47/production config](https://github.com/DanilaH/seeds-bits/actions/runs/46297859716) | PASS; 16 unit + 74 browser, package/channel/live configuration, optimized bundle без DEV hooks |
| [Stability45](https://github.com/DanilaH/seeds-bits/actions/runs/46297859669) | PASS; 140 + 40 + 40 browser, исходные сохранения/fault scenarios |
| [Visual48/49](https://github.com/DanilaH/seeds-bits/actions/runs/46297859698) | PASS: 323 browser; independent comparison/durable/visual checks |
| [First-session/markets/Core Feel/production tutorial](https://github.com/DanilaH/seeds-bits/actions/runs/46297859699) | PASS browser 38+19+19, production 71, visual/menu/reward/recordings и полный demo; полный offline PASS после exact-source повтора из-за ADB offline |
| [Review targeted](https://github.com/DanilaH/seeds-bits/actions/runs/46297859699/job/141455909371) | **18 PASS**: 9 prepare error statuses, exists, reservation refund/failure/reload, уход игрока/гонки, lost launch state/input/banner recovery, non-RuStore channel и прежние review cases |
| [Actual Java plugin + controlled Android/SDK](https://github.com/DanilaH/seeds-bits/actions/runs/46297864238/artifacts/15324985312) | **28 PASS**, отдельно от реального SDK. [Сохранённый JSON](evidence/native-controlled.json). Дополнительно весь native ads harness: **68 PASS**. Он проверяет review blocker, доставку четырёх диагностических фаз в native analytics dispatch и отклонение ложных rating/impression events. [JSON](evidence/native-dispatch.json). |

Локально TypeScript/build, 6 целевых unit/28 native-controlled и прежний ads harness PASS; полный unit-набор выполняется CI. Запуск локального browser был блокирован ограничением системных socket/ptrace; браузерная приёмка выполнена в CI проекта, без ослабления проверок.

### Полный Android offline

[Успешный повтор](https://github.com/DanilaH/seeds-bits/actions/runs/46297859699/job/141461480943) · [артефакт](https://github.com/DanilaH/seeds-bits/actions/runs/46297859699/artifacts/15327185474) · [сводка](evidence/android-offline-summary.json). PASS: 3 durable recovery/force-stop, архивы 1/3/5 лет, обновления 12108–12112 с сохранением историй/прав/legacy opt-out, atomic backup recovery, реальные permission/timezone/notification entry, **actual reboot**, 10 native WebView reloads, 20 Classic force-stop и оставшаяся UI/content/Core Feel регрессия. Первый запуск e63c00f потерял транспорт ADB после больших архивов; все последующие результаты привязаны к повтору того же исходника, без изменений приложения и ослабления assertions.

### Реальный SDK: негативные сценарии

**PASS на Android API35 в CI, настоящий SDK review 10.5.2** — [job](https://github.com/DanilaH/seeds-bits/actions/runs/46297859699/job/141457319551), [артефакт](https://github.com/DanilaH/seeds-bits/actions/runs/46297859699/artifacts/15324902994), [результаты/метаданные APK](evidence/real-sdk-demo.json).

| Условия | Наблюдённый SDK ответ | Проверенный исход |
| --- | --- | --- |
| RuStore отсутствует | `RuStoreNotInstalledException` → `not_installed` | launchAttempts=0, prep backoff сохранён, победа/ввод/Home восстановлены |
| Официальный RuStore установлен, аккаунта нет | `RuStoreUserUnauthorizedException` → `unauthorized` | те же сохранённые данные и 0 launch attempts |

Тестовый APK: **com.seedsbits.game.preview, 1.1.2 /12114**, debug candidate с временной CI-подписью, фактически установленный SHA256 `2753d090f0389b2a7c44b1b101b5399a338ef03a44ddcb94f76c67d0df1a4c02`. Это отдельный диагностический APK из того же исходника, не выдаваемый оптимизированный APK с постоянным preview-сертификатом. Production/optimized SDK error mapping проверен сборкой и SDK type identity; реальный показ формы не проверялся.

RuStore: **ru.vk.store, 1.114.0.3 /1114003**, официальный download URL https://www.rustore.ru/download, SHA256 `8b142e9cec01f9e6db8eee61b65ec81f36e3f156f676b8d4cf2d4c36da3a4e7b`; установлен arm64-v8a вариант на API35 emulator. [Log без магазина](evidence/review51-without-store-logcat.txt) · [log с магазином без аккаунта](evidence/review51-store-installed-no-account-logcat.txt). Классы/статусы взяты из настоящих SDK callbacks, без подмены review bridge.

Полный demo/ad/banner gate также PASS: 257.548с, 91 наблюдение, 7680 expected draw frames, hidden=0/moved=0, два fullscreen SDK закрылись штатно. [Сводка](evidence/android-demo-summary.json). Это проверка рекламного SDK, отдельная от ещё не наблюдённой формы RuStore review.

Сценарий QA: классика `[5,5]`, не менее двух сессий и 600000 мс активной игры, reminders=false; удалить единственную пару, дождаться сохранённой победы и окончания награды. Драйвер вызывает обычный результат игры и настоящий SDK, затем проверяет сохранённую победу (`completed=1`, поле пустое), `reviewAttempts=0`, отсутствие `lastReviewAt`, сохранённый prep backoff, доступность ввода и фактическое открытие меню Home. Это disposable профиль CI, без новых production-кнопок или debug UI.

[Предыдущие неуспешные QA-прогоны](evidence/qa-failures.json) сохранены: ранний драйвер не устанавливал boot/focus prerequisites; затем синхронно проверял асинхронный переход Home. Они не считаются приёмкой. В ee5d723 изменён только драйвер: ожидание фактического меню и явная проверка сохранённой победы, без изменения runtime или ослабления assertions. Также сохранены промежуточные DNS precondition FAIL, missing reboot alarm и SDK demo creative без dismissal на предыдущем d6ed610. Причины последних двух UNKNOWN; финальный исходник прошёл реальные reboot и ad close без изменения политики уведомлений/рекламы. Новейший отказ ADB offline на e63c00f сменился полным PASS при exact-source повторе. Первые отказы не удалены и не считаются успешной приёмкой.

## Что ещё не подтверждено

**До публикации:** production package/config проверены сборкой, но актуальная **подпись production APK против RuStore Console не подтверждена**. Исторический production fingerprint `ca2f9ae57a84bba5cc5b844aee65515a88bfde83fe3b5a85ae4d189b6cf8bfe1` получен из [предыдущей проверки APK](../../releases/1.1.2/apk.json) и заново сверен с публичным `store/seeds-release-certificate.pem` через OpenSSL, а не с Console в этом проходе. В браузере нет авторизованной сессии; владельцу задан вопрос о зарегистрированном package/fingerprint. Preview fingerprint отличается по назначению; он не заменяет production-проверку. [Actual unsigned production configuration](evidence/production-config.json) явно указывает releaseSigning=NOT_RUN.

**После публикации:** реальная форма на production package/подписи, установленном поддерживаемом RuStore и авторизованном аккаунте остаётся отдельным пунктом [RELEASE_ACCEPTANCE.md](RELEASE_ACCEPTANCE.md). Требуется наблюдение настоящей формы, длительного ожидания/закрытия/Back/фона/возврата и баннера, затем проверка диагностических событий в кабинете AppMetrica. Callback не сообщает факт отправки/значение оценки. Физический телефон, положительный показ, рейтинг, dashboard delivery и live audience UNKNOWN.

**Граница отказоустойчивости:** потеря одновременно обоих каналов — reply и native state transport — не даёт достоверного in-session сигнала закрытия внешней формы. Игра не возобновляется за её спиной по слепому таймеру; восстановление возможно при возвращении native state либо cold boot. Резервация попытки сохраняется. Focus recovery использует состояние foreground/фокуса игрового Android-окна; поведение положительной опубликованной формы обязательно проверить отдельно. Отсутствие формы в preview не является доказательством дефекта или выставленной оценки.

№51/ledger остаются открыты для этих gates; автоматическая приёмка не подменяет Console/физическую проверку. Общий kit runtime и pins не менялись; **KIT IMPACT: CANDIDATE** — проверяемый lifecycle/fault harness, без upstream extraction в этом пакете.
