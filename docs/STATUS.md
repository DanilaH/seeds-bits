# №51 · безопасный RuStore review · preview 12114

Реализовано поверх 021dcf0/12113. Runtime `204145f4956d9f56b508eec05dae75db1cec103e`, проверяемый source `e63c00fb2d456a99fa4e1da533c02b4d72477e34` (последний commit — только QA diagnostics). Разделены сохраняемая 24h-пауза подготовки и launch-budget; добавлены durable reservation/refund доказанного prelaunch отказа, callback/lifecycle/focus recovery и WebView reattach без повторного launch. Native state snapshot сериализован на UI-потоке; SDK ошибки классифицируются по типам, сохраняя статусы после R8. Review diagnostics проходят native AppMetrica allowlist, без регистрации оценки/показа.

Один подписанный **1.1.2 /12114**, `com.seedsbits.game.preview`, SHA256 `f17fac69bc5b94f99af95cd1d617ef097d6bd08222a8a316a2c4f7b9f068635b`; прежний preview certificate, v2/v3 PASS, 630 payload entries/23 web assets сверены. Main CI: 201 unit +2 model, 15 additional browser, 860 E2E; targeted review18, controlled native28 и native ads/analytics68. Настоящий SDK: not_installed/unauthorized, обе попытки сохранены; demo/banner gate PASS. Полный offline gate PASS после повтора из-за потери ADB: actual reboot, 10 WebView reloads и 20 Classic force-stop; первые отказы сохранены в отчёте.

[Полная поставка и точные evidence boundaries](research/review51-2026-11-29/DELIVERY-12114.md) · [Релизная приёмка](research/review51-2026-11-29/RELEASE_ACCEPTANCE.md). Production package/config проверены unsigned build; актуальное сравнение production certificate с RuStore Console OPEN (нет авторизованной сессии). Реальная опубликованная форма, physical phone, AppMetrica dashboard arrival и live audience UNKNOWN. Обычные условия 2 сессии/10 минут/после победы/2 launch attempts/30 дней, UI/баланс/ads policy и 6 paused experiments сохранены. PR40 draft, без merge/публикации. KIT IMPACT CANDIDATE; runtime kit/pins не менялись.

# №50 · автоматическая приёмка12113 · 28 ноября2026

Исполняемый исходник2790588 поверх12112/4ce4cd4: настоящая первая задача по умолчанию и в production candidate; общий игровой экран и устойчивые пояснения; добровольный шестишаговый Learn. Все шесть запусков CI проекта SUCCESS:195unit/844E2E/71production-tutorial,420сравнений с0pxразницы, прежняя45/47/48/49регрессия и полные offline/demo Android. Demo прошёл второй попыткой на том же APK; первоначальный SDK dismissal timeout сохранён.

Один подписанный1.1.2/12113,com.seedsbits.game.preview,SHA25651d21b8595191753b1e6405f1a71e100152b708e560a9dcad99c79f6e9a9e267; прежний preview-сертификат,630файлов payload побайтно сверены. Actual12112upgrade сохранил партии/history/resources/pins/opt-out. [Точный отчёт,CI,APK,сравнительное видео и физическая приёмка](research/tutorial-final-2026-11-28/DELIVERY-12113.md). Телефон/понятность новичку/live audience UNKNOWN; PR40draft,без merge/публикации. KIT IMPACT REUSE.

# №49 · автоматическая приёмка12112 · 28 ноября2026

Исходник4ce4cd4 прошёл все6workflows и17jobs проекта;195unit/844e2e/323focused, полные offline/demo Android35 (demo повторен без изменения APK). Подписанный1.1.2/12112 с прежним сертификатом, SHA25685735cd8463be1cd86607c9d408b915d689dab39b9257acffc71065891bcfc94. [Финальные CI/APK/кадры/видео и телефонный gate](https://github.com/DanilaH/seeds-bits/pull/40). №48/49/50 остаются открыты до физического плейтеста.

# Остатки №48 · автоматическая приёмка12111 · 28 ноября2026

VA-06R/VA-02R/VA-04R исправлены небольшим CSS-пакетом. [Полный exact-source отчёт,6зелёных workflows и оба Android jobs](research/visual-residual-2026-11-28/DELIVERY-12111.md). Исходникf7f30fe, подписанный APK1.1.2/12111 с прежним сертификатом; телефон UNKNOWN. Банки/сохранения/уведомления/Settings banner и остальные функциональные исправления12110 сохранены.

# Визуальная приёмка №48 · автоматическая приёмка 12110 · 27 ноября 2026

VA-01–VA-13 реализованы поверх принятой 12109. Исполняемый исходник `6daea5abd6609008e2338476d81e24171714c50a` прошёл все 6 workflows и оба полных Android jobs. Готовы геометрия финалов/меню/языка, пропорциональная внутренняя шкала банки, выразительное рассыпание и durable old→full→next. Из игры удалены управление уведомлениями/временем и result CTA. Два приблизительных native слота 12:30/19:00 предназначены не заходившим сегодня; Android permission/channel и legacy opt-out сохранены. Обычные Settings сохраняют настоящий banner view/request; реальные исключения прежние.

PASS: 193 unit + 2 model + 15 regression browser + 725 e2e; 204 focused VA48; 16 + 74 FA47; 220 повторных проверок кандидата №45; visual 180 + 8; menu 32; first-session/markets/default-feedback 38 + 19 + 19; 93 Java SDK/feedback harness и Capacitor race oracle. Native offline: 3 recovery, 1/3/5-летние архивы, actual 12109 upgrade/2048 receipts/wallet999/pins/legacy opt-out, 16 absence cases, permissions/timezones/reboot/10 reloads, 20 force-stop и весь прежний набор. Demo: 252,435 с, 91 наблюдение, 5546 expected frames, unexpected hidden/moved=0; настоящий permission/Deny, обе Settings round-trip, fullscreen/rewarded/dedup/reload. Пересекающиеся выборки не суммируются.

Выдан подписанный preview 1.1.2/12110, `com.seedsbits.game.preview`, 6 091 755 байт, SHA256 `eb851f94d7362be26e53e7f972a63d6e914142a767ede172f0faaa658fcc633f`; прежний preview certificate, v2/v3, 16K zipalign, 675 payload/23 web assets сверены. [Полная поставка, 13 требований, CI, видео и ограничения](research/visual-acceptance-2026-11-27/DELIVERY-12110.md). Последующий docs-only commit не создаёт новый runtime. Правила, контент, экономика, права, исправления 12109 и шесть paused experiments сохранены. Телефон/субъективный feel/live/audience UNKNOWN; публикации и merge нет. KIT IMPACT REUSE/CANDIDATE; pins и kit CI прежние.

# Функциональный аудит №47 · автоматическая приёмка 12109 · 27 ноября 2026

Исполняемый исходник `96f5ae19588c151c0dd884e80a7f4e56c1d1f71d`, база 12108/e592866. Все 5 CI-прогонов прошли полностью: 193 unit, 616 e2e, 74 focused browser, production config/release compile, visual/menu/feedback/storage и native harness. Полный Android offline PASS: 3 recovery/force-stop, 3 больших архива, обновление 12108/atomic backup, permissions/timezone/notification/reboot, 10 WebView reload с точным сохранением историй и прав, 20 Classic force-stop и прежняя полная регрессия. Demo PASS: 257.625 с, 73 наблюдения, 7150 ожидаемых кадров баннера, hidden=0/moved=0, настоящие fullscreen/rewarded закрылись; награда сохранена один раз.

FA01–04 и дополнительные optional-SDK/notification/reply-proxy дефекты исправлены. Подписанный preview 1.1.2/12109, `com.seedsbits.game.preview`, SHA256 `224d3e16fb84bace07e564f336b24cd572bdaa07810404ffa9cfeda9ef7b756c`, прежний preview certificate; 675 файлов payload и 23 web assets сверены. [Точная поставка, CI, артефакты и ограничения](research/functional-fixes-2026-11-27/DELIVERY-12109.md). Документальная запись после указанного исходника не является новым runtime. Телефон, low/mid/full disk, TalkBack/звук/вибрация и live/commercial/production-signing gates открыты; широкая запись реестра не повышена до полной приёмки. Issue 48 остаётся отдельным визуальным пакетом. KIT IMPACT — REUSE / CANDIDATE; pins прежние.

# Аудит остатков оформления · 27 ноября 2026

Поверх12107 убраны лишние подложки переключателей коллекции/каталога, восстановлен компактный язык, текущая палитра медальных маркеров/превью/теней и scrim, исправлен несуществующий selector приватности и приоритет цвета баннерного резерва. [Причины, охват155 состояний и before/after](research/style-residue-2026-11-27/README.md). Целевой signed preview12108; точные CI/native/source/hash закрепляются в PR40 перед выдачей. Игровые и рекламные контракты прежние; физический телефон UNKNOWN. KIT IMPACT — REUSE.

# Menu & Reward Feel №46 · 27 ноября 2026

Поверх PR40/12106 реализованы одна наградная последовательность и закрытие фактически видимой банки, защита milestones от replay/restore, непрерывная upright поза тетради, локальные переходы/тактильность меню и компактный язык. [Причины, изменения и приёмка](research/menu-reward-feel-2026-11-27/README.md). Целевой signed preview12107; exact-source CI/native/audio/hash перед выдачей закрепляются в PR40. Экономика, сохранения, Core Feel поля, pins, реклама и paused experiments прежние. Телефон UNKNOWN. KIT IMPACT — REUSE.

# Тетрадковый финиш и подпись новой игры · 26 ноября 2026

По плейтесту12105 выпрямлены карточки финиша задачи/страницы/тетради; закладка закреплена внутри листа. Подпись новой игры сокращена до «Выберите сложность.» / «Choose a difficulty.»; для неё зарезервировано место перед закладкой без уменьшения шрифта. [Сценарии и кадры](research/bookmark-followup-2026-11-26/README.md). Целевой подписанный preview12106; точные итоговые gates/hash — в PR40 после CI. Физический телефон UNKNOWN. Сохранения и весь технический контракт №45 сохранены. KIT IMPACT — REUSE.

# Quiet Table · техническая стабильность №45 · 26 ноября 2026

В PR40 исправлен контракт durable move/Undo/Add: мгновенный ввод сохранён, pending/failure явные, последнее подтверждение записи не может подтвердить более новый ход. New Classic был атомарным; исправлены преждевременные ожидания новой партии и Resume в тестах. Реальный Android trace воспроизвёл raw1124 → draw1076 в одной nativeMs при pending layout; позиционирование и рекламная политика прежние. Native demo aefeb1b — PASS: непрерывный баннер, genuine fullscreen/dismissal/reward и dedup.20 Android process-death циклов — PASS; старый Expert disk-read переведён на тот же durable barrier. [Причины и доказательства](research/stability-2026-11-26/README.md), [приёмка12105 и правила выдачи](research/stability-2026-11-26/DELIVERY-12105.md).

Общий CI62ee0c2 — PASS:172 unit +2 model +15 regression browser +552 e2e; отдельная серия140 fault/atomic/resume +80 исходных повторов — PASS. На неизменённой12104 исходный26→28 воспроизведён2/20. Preview12105 подписывается прежним сертификатом; **выдача требует полного CI и обоих native jobs на точном итоговом HEAD**, source/hash берутся из финального signed artifact, итоговые ссылки — в PR40. Стиль №43 и reach №44 приняты и сохранены; Wire10, права, раскладки и шесть выключенных экспериментов не менялись. Физический телефон/аудитория UNKNOWN. KIT IMPACT — REUSE / CANDIDATE draw-aligned QA.

SDK demo48d5561 отдельно зафиксировал повторяющееся видео без видимого Close; причина UNKNOWN до сравнения с официальным SDK sample/телефоном. Повтор demo того же48d5561 — PASS ([artifact15141859844](https://github.com/DanilaH/seeds-bits/actions/runs/45867651090/artifacts/15141859844)); первый FAIL не удалён. Пассивные logcat/media/activity diagnostics добавлены в QA-драйвер, policy/callbacks не менялись. Собственная ошибка scope последнего Expert assertion исправлена; полный native gate повторяется перед выдачей. Неуспешные прогоны не считаются приёмкой.

# Quiet Table · полировка №43–44 · 26 ноября 2026

Принят пакет [визуальной полировки](research/quiet-polish-2026-11-26/README.md): полоса подменю и native bars, компактные баночки, цветной архив финала, безопасная закладка, Home/каталог/настройки/подтверждения. Reach-кандидаты классифицируются существующим checkPair в зелёные и мягкие красные. База12104; последующая техническая приёмка и сборка12105 описаны выше. Стиль и экономика прежние. KIT IMPACT — REUSE.

# UI-аудит после плейтеста · 26 ноября 2026

В PR40 исправлены повторяющиеся переполнения подписей тетрадей, смешанные рамки/скругления, отступы предложения подсказки и почти невидимая тень меню. Фильтр каталога удалён. По прямому запросу владельца добавлена подсветка геометрически достижимых цифр при выборе; значение пары по-прежнему проверяется обычными правилами. [Изменения, сценарии и границы проверки](research/ui-audit-2026-11-26/README.md). Подписан [preview 12103](research/ui-audit-2026-11-26/DELIVERY-12103.md), сертификат совпадает с 12102. Физический телефон и аудитория проверяются отдельно. KIT IMPACT — REUSE.

# Плейтест «Тихого стола» · 26 ноября 2026

PR40 дополнен защитой входа от интерстишиала, выбором следующей Классики из результата, явным выходом в меню, прогрессом медали на листе дейлика, праздником победы и заметным восстановлением тупика. Меню без партии сохраняет иллюстрированную карточку. Звуковой банк заменён на OGG-фишки Kenney Casino Audio. [Сценарии и границы проверки](research/playtest-2026-11-26/README.md). Тетрадка меню нажимается, левитирует с отдельной связанной тенью и учитывает reduced motion/фон. Preview 12102 собирается штатным подписанием. Физический плейтест звука и вибрации остаётся за владельцем. KIT IMPACT — REUSE.

# Меню, тетради и реклама · 25 ноября 2026

[PR №32](https://github.com/DanilaH/seeds-bits/pull/32) реализует [задачу №31](https://github.com/DanilaH/seeds-bits/issues/31) поверх PR25 и preview 12088. В меню доступны три режима. Результат Классики ведёт в меню, сложность выбирается при старте новой партии. Тетрадь открывает сетку из 24 задач и отдельный выбор номера или темы. Быстрое продолжение берёт адрес последней сыгранной задачи из сохранения.

Полевые переходы используют единый рекламный интервал. Технический отказ от показа оставляет баннер видимым. Поле, результат, меню и каталог используют один Android view и место под баннер. Правила пар, каталог, дейлики и экономика сохраняют прежние данные. Ревизии полей и Wire10 сохраняются, добавлен адрес последней сыгранной тетради.

[Сценарии и границы приёмки](research/menu-package-2026-11-25/README.md). Пройдены 158 модульных и 18 целевых браузерных проверок, 36 сценариев первого сеанса, 19 браузерных проверок рынков и 49 проверок Java со стабами SDK. Подписан preview 1.1.2 (12091) сертификатом 12088. Android API35 подтвердил обновление с 12088 и прохождение 108 цифр офлайн. Полный CI и непрерывная запись баннера проверяются отдельно. Физический телефон и TalkBack остаются без проверки. **KIT IMPACT — REUSE.**

# Latest — каталог v5 · 24 ноября 2026

По [задаче №20](https://github.com/DanilaH/seeds-bits/issues/20) пересобраны 2 400 прежних слотов, включая неизменное обучение №1, и 365 дат, за которыми следует детерминированная выдача v5. Перед полной генерацией проверены тетради №5/20/40/65/95. Ветку PR №19 сверили и соединили с актуальным PR №9. [Банк, график, паспорта и проверка](research/daily-notebook-design-2026-11-24/catalogue-v5/README.md). Wire9 защищает новые назначения. Старые поля, история, счётчики и права сохраняются. Физический плейтест и дата выпуска открыты. **KIT IMPACT — REUSE.**

# Latest — переработка старых тетрадей и постоянных дейликов · 24 ноября 2026

Подготовлено 2400 новых раскладок для 100 существующих тетрадей (задача 1 остаётся исходным обучением) и 365 ежедневок на 25.12.2026–24.12.2027; дальше отдельная детерминированная версия выдачи. Старые назначенные поля, ID, Undo и награды сохраняются. Wire8 закрепляет версию тетради, старые клиенты не должны перезаписывать такой сейв. [Банк, доказательства и приёмка](research/daily-notebook-design-2026-11-24/catalogue-v4/README.md). Код-кандидат поверх PR18; CI и физический телефон — отдельные ворота. **KIT IMPACT — REUSE.**

# Latest — тематические тетради и дейлики · 24 ноября 2026

Интеграционная ветка: замороженный банк pilot v3 из PR17, 96 задач в четырёх новых тетрадях, 24 дейлика на 1–24 декабря 2026. Старые 2400 задач и daily v1 не перезаписываются; календарная дата является единицей награды. Wire7 применяется к новым ID/назначениям; legacy остаётся v6. Это код-кандидат, не подтверждённая сборка. CI, проверка полного старого банка и физический телефон — до принятия. **KIT IMPACT — REUSE.**

# Latest — разные размеры, плотность и стратегии Классики · 24 ноября 2026

Preview 1.1.2 (12083) варьирует стартовые размеры Классики на всех ступенях: 16/18/20, 24/28/32, 40/45/50 и 72/81/90. Для каждого размера есть плотные и разрежённые старты; отбор учитывает проверенные развилки, структуру и историю. [12 партий с путями, замеры и сравнение с 12082](classic-difficulty-2026-11-12/pilot-12083/README.md).

[Android-эмулятор](https://github.com/DanilaH/seeds-bits/actions/runs/45253917438) подтвердил обновление 12082 → 12083, старую партию на 27 цифр, «Отмену», все 12 стартовых размеров и восстановление прокрутки Эксперта. [CI PR №9](https://github.com/DanilaH/seeds-bits/actions/runs/45253929362) прошёл. Сложность, интересность и семечки в минуту остаются для плейтеста на физическом телефоне. **KIT IMPACT — REUSE.**

# Latest — история раздач Классики и preview 12082 · 23 ноября 2026

Закрыты GA-01 и GA-03 аудита №16. В [PR №9](https://github.com/DanilaH/seeds-bits/pull/9) отбор сравнивает фактически выданные рецепты и формы поля на проверенных путях. Сравнение 18 408 раздач включает два диапазона свежих seed и по три серии из 100 на сложность. В соседних партиях Высокой точный повтор перед первым добавлением снизился с 12 до 0 из 276. [Отчёт, команда и исходные данные](classic-difficulty-2026-11-12/SERIES_12082.md).

Preview 1.1.2 (12082), runtime `eae2bcbeaaa1a5c76872dddc7a7f79844988b60e`. [Общий CI](https://github.com/DanilaH/seeds-bits/actions/runs/45235845364) и [обновление 12081 → 12082 на Android API35](https://github.com/DanilaH/seeds-bits/actions/runs/45235845420) прошли. Плейтест на физическом телефоне остаётся для баланса, разнообразия и семечек в минуту. **KIT IMPACT — REUSE.**

# Latest — пилот четырёх сложностей Классики · 23 ноября 2026

В [PR №9](https://github.com/DanilaH/seeds-bits/pull/9) доступна новая выдача 18/28/45/81 с проверенными путями и чередованием по структуре. Сборка preview 1.1.2 (12081), исходник `d450a61893923b61115dd2ac5dbc7c4f2c8fff9a`. Обновление 12080 → 12081 прошло на Android 35, включая сохранённую Высокую на 27 цифр. Прошли 128 модульных и 399 локальных браузерных проверок. [12 партий, сравнение, APK и Android-замеры](classic-difficulty-2026-11-12/PILOT_12081.md).

Плотные поля и сохранения проверены технически. Окончательные размеры и ощущение сложности ждут телефонного плейтеста. Часть аудита №14 по тетрадям, дневной кривой и семечкам за минуту остаётся отдельной. **KIT IMPACT — REUSE.**

# Latest — выбор сложности новой классики по видео Cross Math · 23 ноября 2026

По прикреплённой записи `video_2026-11-23_17-27-21.mp4` (режим **Cross Math / Main → New Game**, 00:00–00:10) в рабочую [ветку PR #9](https://github.com/DanilaH/seeds-bits/pull/9) перенесён **паттерн**, а не чужие ассеты/генерация: раздельные «Продолжить» и «Новая классика», компактная нижняя панель с **тремя существующими** ступенями (18/28/27 цифр), выбор одним тапом, текущая сложность, безопасная отмена и подтверждение замены незавершённой классики. Переход из тетради сохраняет её поле и Undo. **Expert, таймер, стартовый Play и события не добавлены**, шесть приостановленных помощников остаются выключены. [Протокол и границы референса](research/classic-new-game-reference-2026-11-23/README.md), [ADOPTION_LEDGER](porting/ADOPTION_LEDGER.json).

**PASS в коде/эмуляторе:** runtime `5de066f39ad839b32dad3a21802f6c34147e0fe8`; [Check and build #45179150418](https://github.com/DanilaH/seeds-bits/actions/runs/45179150418) — SUCCESS: 125 unit + 2 model, 15 additional browser regression, **393 e2e**, Android debug/native harness, web/Yandex builds. [Browser artifact #14818734487](https://github.com/DanilaH/seeds-bits/actions/runs/45179150418/artifacts/14818734487) содержит реальные JPEG 390×844 RU и 320×568 EN, браузерное видео `classic-new-flow.webm`, проверку компактной высоты и сохранения прежней партии. [First session preview #45179150571](https://github.com/DanilaH/seeds-bits/actions/runs/45179150571) — SUCCESS. **Не подтверждено:** установка именно нового подписанного APK и реальная управляемость панели на физическом телефоне, звук/вибрация, TalkBack и аудитория. KIT IMPACT: REUSE.

# Latest — телефонный отчёт: тетрадь 4, задача 6 · 23 ноября 2026

[Issue #12](https://github.com/DanilaH/seeds-bits/issues/12) фиксирует присланный снимок и слова игрока «пары не кликаются». Затронут **наш** режим тетрадей, `book-v1-78` (том 4 / задача 6), 12 цифр. Не референс Easybrain/NADO. **Build/package/Android-модель на пользовательском снимке не видны**, а сам статичный снимок не доказывает, как именно обрабатывались касания.

По пересчитанному полю `000200060600070060006000000085700500064000000` найдено **4 допустимые пары**: индексы `(7,9), (7,16), (16,20), (37,38)`. Это **точное стартовое поле** из `src/notebook-extra.json`, `book-v1-78`. Обе отмеченные на снимке пары легальны; вертикальная `(7,16)` ведёт к тупику, нижняя `(37,38)` оставляет решение. Записанный и независимо воспроизведённый путь `(16,20) → (13,21) → (3,19) → (28,29) → (20,24) → (7,9)` полностью очищает 12 цифр за шесть ходов. Это не ошибка генератора. Никаких правил/экономики/контролов не меняли.

**Проверено в коде и эмуляторе:** `36232f3f3a961341033722388ece6662b93abcc0`. [Общий CI #45130580082](https://github.com/DanilaH/seeds-bits/actions/runs/45130580082) + [#45130587253](https://github.com/DanilaH/seeds-bits/actions/runs/45130587253) — SUCCESS, 125 unit / 379 browser e2e / Android debug + native harness. [First session preview CI #45130580035](https://github.com/DanilaH/seeds-bits/actions/runs/45130580035) — SUCCESS; [JSON + снимки реальных Android ADB taps](https://github.com/DanilaH/seeds-bits/actions/runs/45130580035/artifacts/14798176466) на Android API35 / WebView124, `com.seedsbits.game.preview`, debug 12074: обе пары удаляются, Undo работает, после Home→Return ввод не блокируется, шестиходовое прохождение успешно. Unit: `tests/book78-report.test.ts`; browser touch: `e2e/notebook-78-phone-report.spec.ts`; ADB: `scripts/markets/android.mjs:verifyReport78Taps`. **Это не физический телефон и не проверка живой рекламной загрузки.**

**Следующая проверка:** попросить короткую запись касаний по соседним 6+4 прямо на телефоне и точный versionCode; выяснить, подсвечивается ли хотя бы первая цифра. При блокировке — фиксировать причину раннего выхода `choose()` (`busy`, `paused`, `dialog`), `#app.inert`, native lifecycle и live banner. Не стирать сохранения. До доказанной ошибки не вводить автозапрет невыигрышных ходов. **KIT IMPACT: NONE**.

# Latest — PR #11: исправления UI-аудита реализованы и проверены, 23 ноября 2026

В рабочей ветке [PR #9](https://github.com/DanilaH/seeds-bits/pull/9) устранены шесть замечаний [независимого PR #11](https://github.com/DanilaH/seeds-bits/pull/11): адресная карточка «Прогресс → Тетрадь 1» независимо от `new/done`, короткие уроки с сохранением позиции поля, 60px между текущей партией и режимами на 390×844, год архивов другого года, цель «До бронзы — 7 дней» при 0/7 и видимые семечки в общих баночках с корректным склонением. Особое правило края строки сохранено в коротком уроке; существующее «Получилось!» не дублируется.

**Последний runtime / тесты:** `b4e005df87066a5ecfb3bb4becdc74d030dc71aa`; [Check and build #45062012299](https://github.com/DanilaH/seeds-bits/actions/runs/45062012299) — **SUCCESS**, 122 unit + 2 model unit, 15 дополнительных browser regression, **377 browser e2e**, web/Yandex, Android debug/native regression. Реальные материалы: [browser checks artifact #14770431009](https://github.com/DanilaH/seeds-bits/actions/runs/45062012299/artifacts/14770431009) с JPEG меню и 3-го урока 390×844, непрерывный Playwright видео-маршрут через фильтр → прогресс → том 1 → сохранённую задачу 2. [Полный протокол](research/first-session-2026-11-20/implementation/PR11_FOLLOWUP_20261123.md) и обновлённый [реестр](porting/ADOPTION_LEDGER.json).

Повторный [прогон #45062012290](https://github.com/DanilaH/seeds-bits/actions/runs/45062012290) после Maven Central HTTP 429 завершился успешно. В нём использованы временный сертификат CI и прежний номер сборки 12073. Выданный владельцу подписанный 12073 содержит более ранний runtime. При повторной сверке все 670 записей его неподписанной полезной нагрузки совпали с базовым APK из [артефакта #14766068593](https://github.com/DanilaH/seeds-bits/actions/runs/45052405261/artifacts/14766068593).

Владельцу передана подписанная портретная **1.1.2 / 12074**, `com.seedsbits.game.preview`, SHA256 `cd21e72b986e9ecdf40161c4c3344458ec5012c7e830fc72b77a591d63f644d0`. Ключ восстановлен из приватной резервной копии. Подписи v2/v3 действительны. Отпечаток сертификата `ee910b7ef7ed79fe27f15c26f8b70324133ac77c87d137a09c492e7b2bb7de30` совпадает с выданной 12073. Все 670 записей в подписанном APK побайтно совпали с [неподписанной сборкой CI](https://github.com/DanilaH/seeds-bits/actions/runs/45122643720/artifacts/14794622140) на [`49a49f5`](https://github.com/DanilaH/seeds-bits/commit/49a49f525a9072ce89f7f967063edafd818a4155).

[Целевой Android CI](https://github.com/DanilaH/seeds-bits/actions/runs/45122643720) и [общий CI](https://github.com/DanilaH/seeds-bits/actions/runs/45122650067) на `49a49f5` прошли. Android 35 / WebView 124 обновил 12073 → 12074 с сохранением поля, числа записей истории и темы. В эмуляторе обе сборки подписаны одним временным ключом. [JSON и видео](https://github.com/DanilaH/seeds-bits/actions/runs/45122643720/artifacts/14795085931) подтверждают оба порядка последней пары, 4 семечка, «1 из 24», открытие задачи 2 и системный Back.

**Физический телефон, TalkBack, звук, вибрация, реальные SDK и живая аудитория не проверялись.** Для подсказки о режимах следующая проверка с новичком: после первой победы найти сегодняшнюю задачу и вернуться в текущую тетрадь. Шесть экспериментальных помощников выключены в baseline. KIT IMPACT: REUSE.

# Latest — редизайн 12073: повторная QA-приёмка закрыта, 22 ноября 2026

PR #9: [финальный протокол](research/first-session-2026-11-20/implementation/CALM_SCREENS_12073_FINAL.md). [PR #10](https://github.com/DanilaH/seeds-bits/pull/10) со спецификацией и всеми 14 JPEG-макетами **объединён в рабочую ветку PR #9** (merge `f81a479`); это не merge в `main`. На игровом runtime `bacf41f` (последующие изменения только в QA) общий [CI](https://github.com/DanilaH/seeds-bits/actions/runs/45052405257) и [Android first-session CI](https://github.com/DanilaH/seeds-bits/actions/runs/45052405261) — SUCCESS. Успешный [font-layout audit](https://github.com/DanilaH/seeds-bits/actions/runs/45051338930): 229 + 337 = **566 Android-состояний** при 100/150/200% без падений или текстовых overflow.

Из `markets-android` первого CI извлечён и независимо просмотрен `calm-first-win-to-task-2.mp4`, 2,7877 с / 93 582 байта, SHA256 `df77be463d233695f6a6c8eec2bdb3edd50bbd248e06ed4bb1908d4960689948`: начало — последняя пара задачи 1; конец — **действующее поле задачи 2 с восемью цифрами**. Android 35/ WebView 124 подтвердил обновление 12072→12073, Back и сохранения через CI; подпись выданного 12073 была проверена в предыдущей поставке, исходный подписанный APK сейчас повторно не анализировался. Шесть экспериментальных помощников выключены.

**Не закрыто физической приёмкой:** установка/обновление подписанного APK на реальном телефоне, TalkBack, звук/вибрация, реальные SDK и оценка новичков. Исследовательские результаты и коммерческие метрики не менялись. KIT IMPACT: REUSE / CANDIDATE QA.

# Latest — редизайн игровых экранов, 22 ноября 2026

В [PR №9](https://github.com/DanilaH/seeds-bits/pull/9) реализовано [ТЗ из PR №10](https://github.com/DanilaH/seeds-bits/blob/825b9c1f257d34f34beb2b9944092380e947c508/docs/design/calm-screens-2026-11-22/README.md). Исходник сборки `bacf41ffaebaf2100754111bf731cf68bb960404`. Портретный preview **1.1.2 (12073)**, package `com.seedsbits.game.preview`, SHA256 `e065c6750a13de20853d32a7ce1176f1e9f0d43dca342e1e9a951e22cdb68997`. Проверены подписи v2/v3, совпадение сертификата с 12072 и побайтовое совпадение веб-ресурсов релизной и эмуляторной сборок. Rubik поставлен локально с OFL.

- **Chromium.** 122 модульных теста, 355 общих браузерных, 32 сценария первого запуска и 19 языковых и портальных. Проверены пустоты, оба порядка перехода через край строки, препятствия, ошибка записи, повтор победы, дата 13 ноября, смена суток, «Добавить 9» с отменой и совпадение подписи с открытой задачей. Переход во время полёта завершил эффект, после перезапуска и повтора в баночке осталось 4 семечка. Сняты 56 JPEG в обеих темах и размерах 320×568 и 390×844 и два ролика. [Общий CI](https://github.com/DanilaH/seeds-bits/actions/runs/45044503520)
- **Android API 35, WebView 124.** Обновление 12072 → 12073 сохранило поле, историю и тему. На 320×568 оба порядка последней пары привели к 4 семечкам, 1 из 24 и задаче 2. Android Back из паузы вернул к полю с доступной отменой. Сверены архив на ES и PT-BR, смена языка с выбранной цифрой, портретная блокировка и одинаковый масштаб WebView при системных 100%, 150% и 200%. [Целевой CI](https://github.com/DanilaH/seeds-bits/actions/runs/45044503516)
- **Границы проверки.** Физический телефон, TalkBack, живые рекламные показы и прохождение новичком остаются отдельными проверками. Все шесть экспериментов выключены в baseline. KIT IMPACT — REUSE. Использованы существующие контракты сохранения наград, отмены и анимации.

# Latest — фиксированный размер текста на Android, 22 ноября 2026

По решению владельца игровая WebView использует масштаб текста 100%. Preview **1.1.2 (12072)**, package `com.seedsbits.game.preview`, исходник `439a3af4ca8a48cdb78084d1d8d20dd892bacbf4`, SHA256 подписанного APK `d1e494ec01c864422b04bbd7ece69f45a4a74e554c80e9c877dacfee83466d7d`. Сертификат совпал с 12071. Все 668 файлов полезной нагрузки проверены против release-сборки CI.

На эмуляторе Android API 35 при системном 100%, 150% и 200% в окне 320×568 совпали ширина и высота первой инструкции, цифры и кнопки «Играть». Обновление с 12071 сохранило поле, историю и тему. [Запуск и результаты](https://github.com/DanilaH/seeds-bits/actions/runs/45020378970/attempts/2). Физический телефон в проверке не участвовал. KIT IMPACT — NONE.

# Latest — портретный Android, 22 ноября 2026

[PR № 9](https://github.com/DanilaH/seeds-bits/pull/9), preview **1.1.2 (12070)**, исходник APK `565aec0`. Android запускает игру вертикально по настройке главной Activity. В пакетном сравнении веб-ресурсы совпали с 12069 побайтно, подписи v2/v3 проверены с прежним сертификатом. [Паспорт APK](research/markets-localization-2026-11-21/APK_12070.json).

На Android 35 в контрольном окне 320×568, шрифт 200%, прошли запуск при повёрнутом устройстве, повороты 90°/270° с выбранной цифрой и сохранение поля, истории и темы при обновлении с 12069. [Проверка точного APK](https://github.com/DanilaH/seeds-bits/actions/runs/45009391477). На дополнительном окне 390×796 проверка полной видимости английской подсказки при 200% выявила ограничение. Экранный аудит отдельно сохранил тайм-аут перехода к далёкой цифре при 200% на 320×520, воспроизводившийся в 12069. Физический телефон не участвовал. KIT IMPACT — NONE.

# Latest — обратная связь поля и откат, 21 ноября 2026

PR № 9, preview **1.1.2 (12066)**, ревизия `619bbcb`. Добавлены эффекты попыток соединения, текст «Добавить» в тупике, «Открыть тетрадь» после победы в классике и откат на указанное число ходов. Физический телефон и плейтест остаются открыты. [Проверки и паспорт APK](research/ux-handoff-2026-11-21/ACCEPTANCE.md). KIT IMPACT — REUSE.

# Latest — системный шрифт, 21 ноября 2026

Аудит PR #9 прошёл 540 состояний на Android 35 при системных 100%, 150% и 200% и 418 состояний в браузере при 200%. Исправлены подсказки первого запуска в альбоме, длинные заголовки, название баночки и подписи результата классики. Сборка **1.1.2 (12065)** сохраняет поле и отмены при обновлении с 12063. [Отчёт и паспорт APK](layout-audit-2026-11-20/SYSTEM_FONT_12065.md) · KIT IMPACT — IMPROVE.

# Latest — compact pause menu, 21 November 2026

PR #9, исходник `df6b596`. Крестик в одной строке с названием в меню паузы. Включены три исправления 12062. Общий CI 44890079875 и целевой CI 44890076049 зелёные. Android 35 прошёл альбом при системных 200% и обновление 12061 → 12063. Выдан подписанный preview **1.1.2 (12063)** с прежним сертификатом. [Проверки и паспорт APK](research/first-session-2026-11-20/implementation/MENU_12063.md). KIT IMPACT · REUSE.

# Latest — first-session follow-up, 20 November 2026

PR #9, исходник `6d67fea`. Исправлены первый обязательный переход через край в тетради, читаемость альбома 568×320 при 200% и смена подписи открытой задачи после полуночи. Общий и целевой CI зелёные. Android 35 прошёл альбом и сохранение партии при обновлении 12061 → 12062. Оптимизированный preview 12062 собран. Выдача подписанного файла ждёт восстановления среды. [Приёмка и Android-кадры](research/first-session-2026-11-20/implementation/FOLLOWUP_12062.md). KIT IMPACT · REUSE / CANDIDATE.

# Latest — first-session test APK, 20 November 2026

PR #9 поверх PR #8: чистый профиль в opt-in тестовой сборке сразу открывает настоящую `book-v1-1`; результат «1 из 24», добровольная кнопка «К задаче 2». Исправлены первая команда при 200%, партнёры по легальным путям, объяснение обязательного пропуска до хода/согласование лампочки и дата архива. Runtime `7ad737e`, финальный QA `0c33b38`. CI 44766644206: 118 + 2 unit, 320 + 15 browser, web/Yandex, Android debug/native doubles. CI 44766629267: 25 targeted browser и Android 35 offline update/fresh/font200; старый optimized 12054 → optimized 12061 сохранил партию и права, Undo в debug того же runtime вернула поле. Подписанный **1.1.2 / 12061**, `com.seedsbits.game.preview`, тот же preview-сертификат; 667 release entries и web assets сверены. Есть запись до задачи 2 и два кадра 200%. Физический телефон, понимание новичками и live audience ещё не проверены. Default first entry, шесть выключенных экспериментов, правила, native/dependencies/pins сохранены. [APK, запись и точные границы](research/first-session-2026-11-20/implementation/ACCEPTANCE.md). KIT IMPACT: REUSE / CANDIDATE (QA).

# Latest — layout feedback, 20 November 2026

PR #8 исправляет обучение, дальнюю подсказку, предупреждение сохранения и перенос текста. Runtime `204b186`; правила, сохранения/награды, native runtime и шесть выключенных экспериментов сохранены. CI 44734437466: 107 + 2 unit, 320 + 15 browser, web/Yandex и Android debug. Целевой CI 44734430875: 26 browser и optimized release; локальный маршрут — 12 сочетаний / 639 состояний без ошибок. Android 35: оба курса и подсказка прошли 12 сочетаний на e417397; обнаруженный случай 320×520 / 200% исправлен измерением реальной строки и повторно прошёл на финальном исходнике (поле 58 px, повтор сохраняет 88 цифр; run 44734430854). Полная матрица на последнем SHA не повторялась, телефон/аудитория не проверены. Подписанный preview **1.1.2 / 12054** заменяет 12052/12053, payload и сертификат preview проверены; аналитика выключена, реклама тестовая. [Изменения, кадры, APK и точные границы](layout-audit-2026-11-20/FIXES.md). KIT IMPACT: REUSE; предложение по QA отдельно, pins прежние.

# Latest — Classic Add feedback, 20 November 2026

PR #7: классика явно подтверждает добавление без новых пар и показывает фактическое число цифр следующего плюса. Если он не помещается в 1800 ячеек, предлагаются отмена/новая партия. Статус вычисляется из поля и существующей истории; Undo/reload не оставляют старых чисел. Правила/лимиты, формат сохранений и выключенные эксперименты сохранены. Локально прошли build, 107 unit и 8 browser-сценариев. Целевой CI 44717985605 прошёл: 8 browser и Android release исходника 4f723e8. Подписанный preview 1.1.2 / 12051 проверен по точному payload и прежнему preview-сертификату, все эксперименты выключены. Общий CI 44717991998 также зелёный: 107 + 2 unit, 302 + 15 browser, web/Yandex и Android debug. Телефонная приёмка открыта. [Сценарии и границы проверки](porting/2026-11-20/FEEDBACK_ACCEPTANCE.md). KIT IMPACT: NONE.

# Latest — shared DOM motion extraction, 14 November 2026

По прямому поручению владельца общий механизм вынесен в mini-games-kit [PR #33](https://github.com/DanilaH/mini-games-kit/pull/33). Seeds подключает неизменённый owned-dom-motion.ts с точным runtime pin `0d5638e8d2146d3d8906e4936ccfa6ec1eeab7d7`; guidance и value-transfer остаются на прежних ревизиях. В main.ts оставлены только игровые состояния выделения и UI policy. Все шесть флагов по-прежнему выключены; правила, сохранения/права, экономика, реклама и choose() busy не меняются. Перенос принят: kit PR #33 объединён в main, 219 unit и 8 browser-контрактов прошли. Интеграция Seeds `322644f` прошла 107 + 2 unit, 298 + 15 browser, 68 targeted help/browser, 18 UI/motion-контрактов, Android build и offline Android 35 upgrade/fresh/lifecycle/font150. [Точная приёмка и границы](owned-dom-motion-2026-11-14.md). KIT IMPACT: EXTRACTED; это авторизованное исключение для одного реального потребителя, не доказательство внедрения в других играх.

# Status — 14 November 2026

UI/motion guidance pinned to `aab9dc8e06bf1b487da9b3a5e67444975e7c8ac0`; strict doctor clean. Source `dda69c6`, same current feature branch and ordinary baseline, all six flags off. Fixed owned/interruptible cell color effects and presentation cleanup, simplified duplicate hint-offer text. Existing input remapping guard, style, durable reward/save order, stock/rights and runtime/dependencies retained. [Acceptance and exact limits](ui-motion-2026-11-14.md).

Final checks: 107 + 2 unit, 298 + 15 browser, 68 targeted help/browser, 18 comparable UI/motion contracts, 43 + 24 native doubles, optimized Android APK; Android 35 offline upgrade from exact 11815 plus 14 fresh/lifecycle/font150 checks passed. Actual native screenshots/recordings are in the delivered review package.

**Installable APK delivery is blocked by the missing previous QA private key.** Prepared payload is 1.1.2 / 11820, com.seedsbits.game.assistqa, test ads, empty analytics keys, baseline. It is unsigned and cannot update the owner's installed 11815. Do not replace the signing identity or erase data; recover qa.p12 / helpqa with certificate f43900f8… first. Physical phone, live ads/revenue and retention were not checked; no store publication or kit runtime change.

# Status — 13 November 2026

## Current: ordinary game, new features paused

После проверки 11814 владелец попросил отключить весь новый продуктовый набор. Текущий QA-профиль — `baseline`: обычные три действия, без Магнита, Плана, лабораторий, A3 и нового рекламного перехода. Существующие права и запасы сохранены, но не показывают и не активируют помощников. Общие исправления подсказок/сохранений и вёрстки оставлены. Это заменяет прежнее решение о текущей выдаче `all`. [Поведение и проверки](help-pause-2026-11-13.md).

## Combined assistance QA — 13 November 2026

По следующему поручению владельца добавлен один общий профиль `all`: все шесть новых флагов включены для ручного тестирования. Магнит и План работают вместе в Классике; обе лаборатории и три контрольные позиции доступны в одном меню. Запас и текущая игра при переходе из отдельных QA-профилей сохраняются. Публичные значения остаются false, QA-пакет/сертификат прежние, реклама тестовая, аналитика выключена. [Состав и приёмка](help-combined-qa-2026-11-13.md). Это явное исключение владельца для общего QA; изолированные варианты и коммерческие ограничения сохранены.

## Assistance UI/feel — 13 November 2026

На `feat/monetization-assists-20261113` поверх `cb042b7` исправлены наложения цифр и подписи помощи, сокращены обязательные объяснения, добавлены причинные эффекты Магнита/перестановки и пошаговый прогресс Плана. Лаборатории обучают доступным действием и состоянием поля. Из 25 повторённых геометрических состояний нарушений стало 0 вместо 11; 52 целевых browser-сценария, 105 unit и build прошли локально. Финальный целевой контроль: 18 UI/feel + 5 landscape; синхронная защита повторного принятия оффера и прежняя высота обычного поля восстановлены. Подробности и границы: [приёмка](help-ui-2026-11-13/README.md). Флаги изолированы, публично выключены; wire/награды/native authority и mini-games-kit не менялись. Телефонный и коммерческий результат не установлен.

## Documentation adoption — 13 November 2026

На рабочей ветке `release/rustore-1.1.2` закреплены [инструкции агента](../AGENTS.md), [проектные решения](PROJECT_DECISIONS.md) и четыре локальных kit-гайда на `1f286e6e98cafee6679a1a0a13519c7bcded97a5`. [Коммерческие исследования](COMMERCIAL_RESEARCH.md) подключены отдельно как draft `6bff183070f6feecad3f561d268145a8500fbb1b` / PR #30. Прежние инструкции из отдельной служебной ветки перенесены с актуализацией фактов.

Это обновление документации: игровой/native-код, runtime pin, зависимости, сохранения и выданный APK не изменены. Подготовлены магазинные материалы в [`design/seeds-bits/rustore`](https://github.com/DanilaH/design/tree/main/seeds-bits/rustore); это не подтверждает отправку приложения на модерацию. Проверки агентской документации: [отчёт](kit-guidance-adoption-2026-11-13.md).

## Prepared APK — 13 November 2026

Подготовлен магазинный APK **1.1.2 / 1102101**: `com.seedsbits.game`, имя «Семечки», постоянный production-сертификат, боевые реклама и аналитика (канал `release`). Runtime совпадает с проверенным `c6c99ce`; релизный build source `ecc3c39`. [Файл и приёмка](releases/1.1.2/README.md).

Проверены v2/v3, live-конфигурация, ресурсы/иконки, R8-мосты/аннотации, отсутствие test hooks и stale assets, 10 web assets и неизменность 663 unsigned entries. SHA256 выдаваемого APK: `fc0cc444f33a4b1024ed12b748b9cb01c51cd344196a00c528d45e6c2b522868`.

На offline Android 35 прошли обновление с прежнего 1102015 с сохранением игры/истории/подсказок/темы и 11 smoke checks. Первые два UI-драйвера не прошли переход к конфиденциальности из-за координат WebView; финальный [run 43382117809](https://github.com/DanilaH/seeds-bits/actions/runs/43382117809) проверил тот же закреплённый payload без пересборки, с безопасным reveal через фокус перед touch tap. [Подробности](releases/1.1.2/acceptance.json).

Ветка `release/rustore-1.1.2`. Физическая установка, реальные показы рекламы и получение событий в кабинете AppMetrica остаются отдельной проверкой. Магазинные материалы подготовлены позднее, см. запись выше; отправка на модерацию не выполнялась. Тестовый пакет `com.seedsbits.game.preview` остаётся отдельным приложением.

## UI acceptance — 13 November 2026

По телефонному скриншоту исправлена статистика финала: три равные колонки с крупными числами, общий центр с заголовком, без переноса «2 + 1». Классика получила очищенное клетчатое поле с семечками и анимацией до 500 ms; композиция центрируется и упрощается при нехватке места. Кнопки доступны сразу. [Изменения и приёмка](classic-result-2026-11-13/README.md).

Runtime `c6c99ce`: [CI 43376098679](https://github.com/DanilaH/seeds-bits/actions/runs/43376098679) зелёный — 212 e2e, 72 + 2 unit, 15 integration/browser, 24 + 30 native cases. Прошли 30 сцен финала, 53 сценария / 394 кадра, четыре первых сеанса и 30 проверок доступности действий. Отдельно проверены 44 пары / 6 добавлений / 3 подсказки при тексте до 200%.

Выдан подписанный **1.1.2 / 11505 без аналитики**, с тестовой рекламой; package/сертификат совпадают с 11502. [Проверка APK](classic-result-2026-11-13/apk.json). Новая сборка не устанавливалась на физический телефон в этой приёмке. Изменения в draft [PR #6](https://github.com/DanilaH/seeds-bits/pull/6), ветка `qa/ui-fixes-20261112`; публикации и отправки на модерацию нет.

## Previous status — 12 November 2026

Все семь пунктов независимого UI/UX-разбора исправлены: видимые действия результата/классики/подсказок, счётчик «Добавить», адаптивные вторичные экраны, постоянная сложность и разные финалы задачи/страницы/тетради. Анимации не блокируют продолжение. [Изменения и приёмка](ui-fixes-2026-11-12/README.md).

Runtime `37e3163`: [CI 43289085244](https://github.com/DanilaH/seeds-bits/actions/runs/43289085244) зелёный — **212 e2e**, 72 + 2 unit, 15 integration/browser, 24 feedback + 30 monetization native cases. Свежие 53 сценария / 394 кадра, четыре первых сеанса / 72 кадра, 30 проверок начальной видимости действий и 30 сцен финала прошли. Действия доступны при открытии во всех целевых состояниях, включая 568×320 с полным полем и крупным текстом. [Сводка](ui-fixes-2026-11-12/acceptance.json).

Выдан подписанный тестовый **1.1.2 / 11502**, без аналитики, с тестовой рекламой; package/сертификат совпадают с preview 11318. [Проверка APK](ui-fixes-2026-11-12/apk.json). Физический звук/вибрация, live SDK и установка на телефоне остаются ручной приёмкой. Ветка `qa/ui-fixes-20261112`; в main ещё 1.1.1, публикации и отправки на модерацию нет.

## Предыдущая приёмка баннера

Компактный адаптивный баннер с запросом высоты максимум 50 dp, реальной геометрией SDK/WebView и однократным системным отступом. В сравнении с прежним исходником поле получило +54 CSS px высоты в портрете и +22 CSS px в landscape. Выдан preview **1.1.2 / 11318**. [Подробности](banner-layout-2026-11-12/README.md).

## Предыдущая приёмка классики

Следующий кандидат: генерация случайных классических полей с тремя сохраняемыми ступенями сложности. В результате один ряд «Легче / Ещё партия / Сложнее», с нативно отключёнными границами и отдельными цветами для обеих тем. Обычная ступень сохраняет прежний состав 28 цифр; первая традиционная партия и старые сохранения остаются. Каталог 128 полей используется только для продолжения/перезапуска старых партий. [Устройство и ограничения](classic-difficulty-2026-11-12/README.md).

Проверена ревизия `69aeee9`, merge `7dd9fcf`, деревья исходников совпадают. [Основной CI 43212103498](https://github.com/DanilaH/seeds-bits/actions/runs/43212103498): 68 + 2 unit, 15 integration/browser, **197 e2e**, production web/Yandex и Android debug. [Preview CI 43212103595](https://github.com/DanilaH/seeds-bits/actions/runs/43212103595): 45 целевых browser-сценариев, записи трёх размеров/тем без page errors и оптимизированный APK. Просмотрены обычные и увеличенные подписи; на 320 px слово «Сложнее» не разбивается. [Приёмка](classic-difficulty-2026-11-12/acceptance.json).

Выдан подписанный тестовый **1.1.2 / 11312**, 5 513 336 байт, без аналитики, с демонстрационной рекламой. Подписи v2/v3, package/сертификат предыдущего тестового **11306**, все unsigned entries и web assets проверены. [Проверка APK](classic-difficulty-2026-11-12/apk.json). Реальная установка поверх на телефоне и субъективная калибровка сложности остаются ручной приёмкой.

Рабочая ветка `qa/classic-difficulty-20261112`, [PR #4](https://github.com/DanilaH/seeds-bits/pull/4). В main ещё 1.1.1; приложение не опубликовано и на модерацию не отправлено.

## Предыдущая приёмка каталога

Классика получила **128 проверенных стартовых полей четырёх типов**, сохраняемую ротацию и защиту от повторов. Первая традиционная партия и текущие сохранения сохранены. «Начать заново» повторяет поле без повторной выдачи семечек за уже достигнутую глубину; «Другое поле» открывает следующее. Изменения и границы гарантии проходимости: [classic variety](classic-variety-2026-11-12/README.md).

Ревизия `55b0c11`, runtime `4847aef`: основной CI — 65 + 2 unit, 15 integration/browser, **192 e2e**, web/Yandex и Android debug; preview CI — 40 целевых browser-сценариев и оптимизированный Android APK. Выдан **1.1.2 / 11306 без аналитики**, 5 513 336 байт. Подпись и package сверены с предыдущим тестовым 11303, AppMetrica key пустой, реклама демонстрационная; все web assets и unsigned payload проверены. [Доказательства](classic-variety-2026-11-12/acceptance.json), [APK](classic-variety-2026-11-12/apk.json).

Рабочая ветка `qa/jar-spill-20261112`, [PR #3](https://github.com/DanilaH/seeds-bits/pull/3), поверх открытого [PR #2](https://github.com/DanilaH/seeds-bits/pull/2). В main ещё 1.1.1; приложение не опубликовано и не отправлено на модерацию. Субъективный интерес новых полей, физический звук/вибрация и реальное обновление на телефоне остаются ручной приёмкой.

# Previous status — 11 November 2026

**Статус уточнён владельцем:** приложение ещё не опубликовано в RuStore и не отправлено на модерацию. Старые упоминания публикации были ошибочны. Подписанные APK и проверки обновления относятся к предварительным сборкам.

Выполнен независимый продуктовый аудит и внесены исправления кандидата **1.1.2 / 1102015**: [находки и причины](PRODUCT_AUDIT_2026-11-11.md), [handoff и проверки](product-audit-2026-11-11/HANDOFF.md), [реальные скриншоты/GIF](product-audit-2026-11-11/README.md). Исходник приложения — `160da8c79fd013f25a64607b7338ed6a65131942`, [PR #2](https://github.com/DanilaH/seeds-bits/pull/2). Источник предварительной аналитики не установлен, исходных CSV в переданном исследовательском архиве нет.

Исправлены durable-семантика завершений/наград, идентификаторы попыток, ранняя воронка с fresh/legacy, ложная save_error от напоминания, preview-изоляция аналитики, поздняя запись настроек из второй вкладки и тесные действия при увеличенном тексте. После обучения доступна короткая задача; подсказки объясняют пару, следующая страница названа явно. Старые форматы прогресса сохранены.

Ранний native UX из этого аудита ошибочно работал с сетью: показ настоящего баннера подтверждён кадром, возможный серверный приём AppMetrica не подтверждён. Из анализа игроков исключить QA-сборки **1102004–1102014**: [точный список](product-audit-2026-11-11/analytics-quarantine.json). Финальная приёмка точного APK **1102015** закрыта: [Android 35 run 43042330546](https://github.com/DanilaH/seeds-bits/actions/runs/43042330546), 7 UX + 11 smoke и install -r upgrade с 1.1.0/1100024; host firewall проверен до boot. OCR собран из закреплённых официальных исходников без недоступных Ubuntu mirrors. Оба APK для CI подписаны одинаковым временным сертификатом. Физическое устройство, реальные SDK/постбеки и наблюдения новых игроков остаются отдельными проверками; технические сценарии не доказывают рост удержания.

Владельцу выдан подписанный прежним production-сертификатом APK 1102015 для ручной приёмки. Подпись, R8 bridges и совпадение всех исходных ZIP entries проверены; телефонный проход не проведён. [Порядок проверки](product-audit-2026-11-11/PHONE_CHECK.md). 1102015 зарезервирован под QA; для магазина после приёмки использовать другой build number, чтобы фильтр тестов не отрезал игроков.

## Предыдущая работа — 9 November 2026

Предварительная сборка 1.0.0 не была опубликована. Выдан обновлённый подписанный APK 1.1.0 (**1100024**), 5 501 048 байт, с тем же пакетом и сертификатом. Он заменяет выдачу 1100023: сохраняет новое оформление медалей и исправляет обрезание нативного поля времени напоминания. Выданы 16 свежих магазинных скриншотов и полностью переснятые GIF/MP4. В магазинном оформлении дополнительно укрупнены и сокращены подписи, проверены уменьшенные превью; мелкая статистика читается при открытии кадра.

Нативная вибрация адаптирована из Road Lines: девять отдельных рисунков, защита от запоздалых вызовов и повторов, приоритет победы. Для отсутствующей настройки вибрация включена; сохранённое false остаётся выключенным. Добавлены явные состояния нажатия без изменения hit area, короткие переходы, точная подсветка отмены и ограничение анимаций больших полей. Награды тетрадей/дейликов летят в общую банку; заполнение показывает 100% перед следующей банкой. Победный отклик однократный и следует после успешного сохранения.

Счётчики подсказок/добавления вынесены в отдельные значки; подпись банки сохраняет геометрию при 100% и смене банки. Исправлены колонки действий в горизонтальной тетради, переносы классики, увеличенный текст и полная видимость основной кнопки результата с двумя наградами. В результате, календаре и у каждого месяца коллекции — одна крупная медаль. На 7/14/всех днях видна полученная ступень; следующая задача показывает заполнение следующего металла. Предыдущие ступени остаются в подписи. Крупная медаль заменяет зелёный круг результата. Новая ступень даёт заметный pop, блик и 32 белых/цветных прямоугольника, ромба и полоски после успешного сохранения. Получение отмечено отдельным контрастным значком. Рядом видны силуэт следующей медали и число оставшихся задач; после золота — сообщение о полной коллекции месяца.

По уточнению владельца от 9 ноября напоминание включено по умолчанию для новых установок и настроек без поля reminders; сохранённое false не переопределяется. При отсутствии разрешения Android однократный запрос следует после сохранённого прохождения сегодняшнего дейлика или по кнопке в настройках. Отказ выключает настройку; автоматически повторно не спрашиваем. Время по умолчанию — около 12:30 по местному времени с возможностью изменения и отключения.

Остальной состав обновления: общий постоянный запас подсказок и повтор раскрытой пары без новой платы; общий прогресс и схематичные баночки; дневные серии с наградами; редкий штатный запрос оценки RuStore без вознаграждения; надёжность сохранений, звук и клавиатурная доступность. Дополнены аналитические события, денежный Ad Revenue и подготовка VK через существующую AppMetrica.

Проверки runtime-исходника `e92bd4915d677caf47f74944402c82d48b483d9c`: 52 + 2 теста модели, 146 + 15 браузерных сценариев, 21 + 16 нативных harness. Дополнительная геометрия — 184 состояния, включая текст 150%, обе темы, баннерные места, обучение и подтверждения. Подпись, ресурсы, точные production assets, настройки рекламы и мосты проверены на выданном APK. Все четыре задания release 24 прошли, включая обновление и чистую установку Android 35. [Отчёт текущей сборки](releases/1.1.0/update-materials/REPORT.md), [APK](releases/1.1.0/update-materials/apk.json), [CI](releases/1.1.0/update-materials/checks.json), [хеши APK и GIF/MP4](releases/1.1.0/update-materials/deliverables.json). Отчёты выдач 1100015–1100023 сохранены как исторические.

Реальные RuStore review, доставка уведомлений под ограничениями конкретного телефона, live-реклама/earned reward и поступление Ad Revenue требуют контрольного прохода на физическом устройстве. Причина прежних трёх save_error не установлена; новая диагностика не доказывает её устранение. Настройка трекера и конверсий VK выполнялась владельцем в кабинетах; контрольная рекламная установка и доставка постбеков этим прогоном не проверялись. Платные кампании и публикация обновления не запускались.

## Historical status — 0.2, 15 October 2026

The following is a historical record for version 0.2; its dependency, release and verification statements do not describe the current pre-release candidate.

Implemented all three agreed work packages: core interaction/UI polish, 24 notebook tasks in four pages, and daily calendar with monthly bronze/silver/gold trophies. See VERSION_02.md for scope, calendar semantics and limitations.

Local verification: TypeScript and production build passed; 13 unit/property tests passed, including all 24 notebook solution paths and daily solutions across four months (including leap February). Ten Chromium browser scenarios passed: onboarding, lessons, rules/undo/restore, persistent hints, offscreen pair navigation, notebook page completion, classic/task isolation, daily completion/restoration, future-date lockout, bronze collection and calendar layout at 320/360/390/430 px. Screenshots inspected for light/dark game, notebook, calendar, menu and bronze trophy.

Browser tests run with an explicit local Chromium executable when SEEDS_CHROMIUM is provided; CI installs Playwright's matching Chromium. Native debug build and Yandex package are generated by GitHub Actions. Android device behavior, live Yandex SDK integration, iOS build/signing and real-user difficulty/retention are not verified. Daily tasks are deterministic locally and mathematically solvable, not manually playtested for every future date. Trophy checks use controlled progress fixtures; no fixture completion is shipped to players.

Web remains TypeScript/Vite/DOM/CSS/SVG. No React, engine, external font, account, backend, ads or payments. Native app icon/splash/signing still need release preparation. The 1,800-cell classic guard is provisional; it does not declare defeat.

CI confirmation: [run 38790676788](https://github.com/DanilaH/seeds-bits/actions/runs/38790676788) passed both web and Android jobs for source commit e66dba87. Artifacts: [Android debug APK ZIP](https://github.com/DanilaH/seeds-bits/actions/runs/38790676788/artifacts/11999453346), [Yandex draft ZIP](https://github.com/DanilaH/seeds-bits/actions/runs/38790676788/artifacts/11999752523), [browser screenshots](https://github.com/DanilaH/seeds-bits/actions/runs/38790676788/artifacts/12000311556). These are test builds, not published store releases.
