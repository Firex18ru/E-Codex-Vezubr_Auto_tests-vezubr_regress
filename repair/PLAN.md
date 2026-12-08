# План ремонта регресса Vezubr

Срез STAGE (com) от 06.12.2026. Сопоставлены точные nodeid из [исходного baseline](baseline/20261201-131550/) и [JUnit полного регресса](../reports/full-regress-20261206.xml). [Точные nodeid всех 66 падений и доказательства](PROGRESS.md#full-regress-20261206--сверка-с-baseline). [Блокеры и вопросы контракта](KNOWN_ISSUES.md).

## Сводка полного регресса

| Статус | Из baseline | Вне baseline | Всего |
|---|---:|---:|---:|
| PASS | 119 | 170 | 289 |
| FAIL · рабочая очередь | 26 | 2 | 28 |
| FAIL · заключительный этап | 10 | 0 | 10 |
| FAIL · FIXED_PENDING_BACKEND | 9 | 0 | 9 |
| FAIL · LEGACY_OUT_OF_SCOPE | 14 | 5 | 19 |
| **Всего** | **178** | **177** | **355** |

ERROR, SKIP и NOT RUN по исходным 178 — 0. Из прежних 123 подтверждённых baseline PASS сохранились 119. Четыре повторно упали, прирост новых PASS из baseline — 0, изменение к предыдущему срезу — **−4**.

Создание и обработка новых заявок идут заключительным этапом. Все упавшие сценарии OLD исключены из ремонта, включая четыре перехода из прежней очереди. Окно «Регистрация в ЭПД» снято со STAGE по сообщению владельца.

## Подтверждённые изменения после полного регресса

- **TOPBAR-LKE-NAV · PASS, 08.12.2026.** Закреплены и проверены переходы к заказчикам, реестрам для заказчика, ЭЗЗ и адресам. Настройки восстановлены. Прирост **+1**, подтверждено **128 из 178** исходных nodeid. [Результаты](PROGRESS.md#topbar-lke-nav-и-topbar-lkz-option--08122026).

- **CARGO-INNER-TNVED · PASS, 08.12.2026.** После сохранения и повторного открытия по тому же URL совпали количество, вес, объём, стоимость и код ТНВЭД. Прирост **+1**, подтверждено **127 из 178** исходных nodeid. [Результаты](PROGRESS.md#cargo-own-reset-и-cargo-inner-tnved--08122026).
- **CARGO-OWN-RESET · BLOCKED, 08.12.2026.** Создание собственного ГМ возвращает «Клиент не найден». Выбор вложенного ГМ недоступен. Полный сценарий редактирования требует подтверждённого способа создания собственного ГМ на STAGE. [Диагностика](PROGRESS.md#cargo-own-reset-и-cargo-inner-tnved--08122026).

- **FILTER-RESPONSIBLE-NEGATIVE · PASS, 08.12.2026.** Текст «Перевозчик» из скрытого меню попадал в поиск по HTML. Проверки в таблице окна назначения подтвердили оба фильтра и сброс. Прирост **+1**, подтверждено **126 из 178** исходных nodeid. [Результаты](PROGRESS.md#filter-responsible-negative--08122026).
- **FILTER-SHIPMENT-NEGATIVE · PASS, 08.12.2026.** У двух заданий №2946 разные ключи и адреса отправления. Проверены включение подходящего задания и исключение одноимённого неподходящего. Оба адресных фильтра и сбросы прошли. Прирост **+1**, подтверждено **125 из 178** исходных nodeid. [Результаты](PROGRESS.md#filter-shipment-negative--08122026).
- **FILTER-USERS-SUBDIVISION · PASS, 08.12.2026.** Фильтр пользователей ЛКЭ и два контроля ЛКП/ЛКЗ прошли полностью. Для подразделения выбрана подтверждённая тестовая опора в `AUTO_math`. Прирост **+1**, подтверждено **124 из 178** исходных nodeid. [Результаты](PROGRESS.md#filter-users-subdivision--08122026).
- **TARIFF-FTL-ML · Playwright, 07.12.2026.** В авторизованной сессии проверены активные редакторы трёх нужных ячеек. Playwright воспроизвёл те же цены в запросе и тот же HTTP 400, что Selenium. Подготовлено ручное сравнение на №26789. [Результаты](PROGRESS.md#tariff-ftl-ml--playwright-07122026).
- **TARIFF-FTL-ML · повторная проверка 07.12.2026.** По ручной проверке пользователя копирование работает. В автоматизированном сценарии с ценами 100 → 200 ₽ отказ воспроизвёлся после Tab и клика вне поля. Статус BLOCKED относится к автотесту, причина расхождения с ручной проверкой открыта. Прирост baseline 0. [Результаты](PROGRESS.md#tariff-ftl-ml--повторная-проверка-100--200-07122026).
- **FILTER-USERS-RESULT · завершено 07.12.2026.** Оба фильтра пользователей полностью прошли на STAGE после уточнения опорных записей и ожидания обновления всех страниц выдачи. Прирост **+2**, подтверждено **123 из 178** исходных nodeid. [Результаты](PROGRESS.md#filter-users-result--07122026).
- **USER-CONTRACTOR · 07.12.2026.** Единственный baseline nodeid группы перенесён из рабочей очереди в BLOCKED. Целевой подрядчик есть в справочнике ЛКЭ и отсутствует в выдаче окна назначения по названию и ИНН. Подтверждено **121 из 178**, прирост 0. [Результаты](PROGRESS.md#user-contractor--07122026).
- **TARIFF-FTL-CC · 07.12.2026.** Оба сценария заблокированы ответом HTTP 400 на сохранение копии. Проверки диалога, сохранения исходника и повторного чтения параметров подготовлены. Два ранее зелёных контроля создания снова FAIL и возвращены в очередь. Прирост baseline 0, актуально **121 из 178**. [Результаты](PROGRESS.md#tariff-ftl-cc--07122026).
- **TARIFF-LUO-SOURCE и TARIFF-LUO-INTEGER · 07.12.2026.** Исправлен порядок подтверждения и проверено сохранение исходников в ЛКП и ЛКЗ. Все три сценария заблокированы на сохранении цен копии. Подтверждено **123 из 178** исходных nodeid, прирост 0. [Результаты](PROGRESS.md#tariff-luo-source-и-tariff-luo-integer--07122026).
- **FILTER-CARGO-TYPE · завершено 07.12.2026.** Оба фильтра грузомест прошли полностью на STAGE. Подтверждено **123 из 178** исходных nodeid с учётом точечных прогонов. К срезу 06.12 добавлены 2 PASS, из них один подтверждён впервые. [Диагностика и результаты](PROGRESS.md#filter-cargo-type--07122026).
- **SUBDIVISION-ID · завершено 07.12.2026.** Оба создания подразделений снова PASS. Назначение пользователя, редактирование и удаление прошли в обеих ролях. Подтверждено **121 из 178** исходных nodeid с учётом точечных прогонов. К срезу 06.12 возвращены 2 ранее учтённых PASS. [Результаты и команды](PROGRESS.md#subdivision-id--повторное-восстановление-07122026).

## Следующие группы поддерживаемого функционала

Продолжить рабочую очередь с учётом подтверждённых зависимостей. Для TARIFF-FTL-ML следующий шаг — сравнить успешный ручной запрос с автоматизированным в авторизованной сессии ЛКЭ на собственном исходнике.

### Актуальные статусы целевых фильтров на 08.12.2026

| Точный nodeid | Регресс 06.12 | Точечный прогон 08.12 |
|---|---|---|
| `tests/test_filter_lke.py::test_filter_users_lke[lke]` | FAIL | [PASS](../reports/filter-targets-20261208/users-final.xml) |
| `tests/test_filter_lkz.py::test_filter_assignment2_lkz[lkz]` | FAIL | [PASS](../reports/filter-targets-20261208/shipment.xml) |
| `tests/test_filter_lkz.py::test_filter_user_responsible_lkz[lkz]` | FAIL | [PASS](../reports/filter-targets-20261208/responsible.xml) |

## Рабочая очередь — 10

| Группа | Тестов | Наблюдение и следующий шаг |
|---|---:|---|
| G7c9985c4f7a9 · создание FTL «Город — Город» | 2 | Контрольные сценарии ЛКП и ЛКЗ дважды не дождались подсказки города отправления до сохранения. Сверить запросы автодополнения и локаторы с успешными шагами создания исходника в TARIFF-FTL-CC. |
| TARIFF-LTL-NAV | 1 | Падение при переходе в список тарифов до открытия формы. URL `/monitor/selection`, на скриншоте раскрыто меню OLD. Сверить маршрут «Справочники → Тарифы» в ЛКЗ. |
| FILTER-REQUESTS-STATUS | 1 | В списке новых заявок ЛКЗ 0 совпадений `request_status`. Проверить доступность фильтра для роли. |
| FILTER-REQUESTS-RESULT | 2 | В ЛКЭ не выполнена проверка исключения заявки, в ЛКП — включения. Сверить записи, фильтры и область проверок по ролям. Все три теста фильтров новых заявок используют существующие данные. |
| INSURANCE-CONTRACT | 1 | В настройках контрагента ЛКП отсутствует ожидаемая опция страхового договора. Сверить договор и доступность его выбора для роли. |
| REGISTRY-HEADING | 1 | На `/registries/request/add/incoming` открыт заголовок «Формирование реестров от Перевозчика». Сверить целевой пункт меню и согласованный текст заголовка. |
| CDR-EXPORT | 1 | На `/request-list` нет `download_excel` по текущему XPath. Проверить наличие, права и состояние экспорта ЛКЗ. |
| ADMIN-EMPLOYEE-FILTER | 1 | JUnit фиксирует отсутствие ожидаемого сотрудника в деталке после фильтра. Сверить выдачу и выбор строки. Для этого падения доступен JUnit без JSON. |

## Блокеры после точечной проверки — 9

| Группа | Тестов | Статус и условие повторной проверки |
|---|---:|---|
| TOPBAR-LKZ-OPTION | 1 | BLOCKED. Мониторинг и задания открываются из верхнего меню, форма и список заявок доступны из бокового. В личных настройках отсутствует опция закрепления «Заявки». Владелец продукта подтверждает контракт для ЛКЗ. После подтверждения повторить полный сценарий. |
| TARIFF-FTL-ML | 1 | BLOCKED. В Selenium после ввода 200 ₽ и выхода из поля сетка показывает 100 ₽, запрос содержит 10000.34 копейки для каждой услуги и получает HTTP 400. Ручная проверка пользователя успешна. Сверить способ ввода и ручной запрос, затем подтвердить полный сценарий с сохранением исходника. |
| CARGO-OWN-RESET | 1 | BLOCKED. Уточнить условия создания собственного ГМ в ЛКЭ и доступность выбора вложенного ГМ. После успешного создания по точному штрихкоду открыть карточку, изменить реквизиты и сверить значения после повторного открытия. |
| USER-CONTRACTOR | 1 | BLOCKED. «Auto LKP» (ИНН 6883106209) присутствует в справочнике ЛКЭ, но отсутствует в окне назначения ответственности тестовому пользователю. Уточнить условия доступности записи или согласовать другую опорную запись с тем же контрактом. После этого проверить полный цикл назначения, делегирования и снятия ответственности. |
| TARIFF-FTL-CC | 2 | BLOCKED. HTTP 400 при сохранении копии. Сервер не определяет Воронеж в ЛКП и Мурманск в ЛКЗ. После исправления разрешения городов полными прогонами подтвердить отдельный ID копии, наличие исходника и три значения после повторного открытия. |
| TARIFF-LUO-SOURCE | 2 | BLOCKED. ЛКП и ЛКЗ создают отдельную копию и сохраняют исходник при выборе «Нет». Запрос копирования сохраняет исходные стоимости вместо введённых. Повторить после исправления редактора ПРР. |
| TARIFF-LUO-INTEGER | 1 | BLOCKED. В ЛКЭ запрос копирования передаёт три дробных значения в копейках и отклоняется с HTTP 400. Повторить после исправления передачи цен и проверки редактора ПРР. |

[Условия воспроизведения и отчёты](PROGRESS.md#tariff-luo-source-и-tariff-luo-integer--07122026).

## Заключительный этап — 10

| Группа | Тестов | Наблюдение и следующий шаг |
|---|---:|---|
| CDR-FTL-ADDRESS | 4 | В форме создания FTL отсутствует `address_radio_button` для четырёх вариантов адресата. Сверить данные адресов и состояние формы на каждом варианте. |
| CDR-LTL-CARGO | 1 | В форме создания LTL отсутствует `add_cargo_place_new_button`. Сверить режим формы и доступность добавления ГМ. |
| CDR-OPEN-REQUEST | 3 | В списке 0 совпадений `click_first_element`. Проверить создание заявки, доступность по ID и этап обработки перед подтверждением, доставкой или перепубликацией. |
| REQUEST-FTL-BARCODE | 2 | На `/order-form/create` отсутствует `barcode_filter_input` при выборе ГМ. Сверить открытие списка и корректность опорного ГМ. |

Приоритет на заключительном этапе у восьми сценариев `test_cdr_ftl`.

## FIXED_PENDING_BACKEND — 9

| Группа | Тестов | Наблюдение и следующий шаг |
|---|---:|---|
| REGISTRATION-MAILBOX | 9 | Все девять повторно дошли до ожидания письма и завершились таймаутом `mail.tm` 60 с. После подтверждения исправления доставки полностью перепроверить регистрацию, подтверждение email, вход и смену пароля по сценарию. |

## LEGACY_OUT_OF_SCOPE — 19

| Группа | Тестов | Наблюдение и следующий шаг |
|---|---:|---|
| OLD-PRODUCER | 5 | Старая городская форма `/new-order/city`, 0 совпадений `producer_select`. Сюда входят журналы OLD ЛКЭ и ЛКЗ и три сценария в `test_order_ftl.py`. |
| OLD-RATE | 3 | Старые формы `/new-order/city` и `/new-order/intercity`, 0 совпадений `radio_button_rate`. |
| OLD-API-CUSTOM-PROPERTIES | 2 | API создания опорной заявки OLD вернул HTTP 400 по обязательным `customProperties`. |
| OLD-MENU | 3 | Три самостоятельные точки отказа меню OLD. В ЛКП `ftl_active_list_button` отсутствует, в ЛКЗ отсутствует атрибут `order_hover`, в ЛКЭ — атрибут `insurers_list_button_lke`. |
| OLD-FILTER-RECORD | 3 | В выдаче всех рейсов ЛКП и застрахованных рейсов ЛКЗ и ЛКП отсутствуют ожидаемые опорные записи. Общая причина отсутствия данных не установлена. |
| OLD-REGISTRY-MENU | 2 | В сортировке ЛКЭ и ЛКП по одному недоступному для клика элементу старых реестров и транспортных документов. |
| OLD-SCENARIO-INTERCEPT | 1 | В сквозном OLD-сценарии перехвачен клик по `additional_requirements` в старой форме заявки. |

## Проверка и учёт

Когда начнётся ремонт, сначала выполнить представителя, затем остальные точные nodeid группы и затронутые ранее зелёные сценарии последовательно на STAGE с `--domain=com`. Учитывать PASS по полному прогону и обновлять учёт по точному nodeid. Полный регресс запускать по команде владельца.

<details>
<summary>Исторический план от 04.12.2026</summary>

Срез от 2026-12-04 с учётом решения по старым рейсам. Результаты взяты из выполненных прогонов на STAGE (com). [Baseline](baseline/20261201-131550/), [сводка серии](../reports/stage-recheck-20261204-chrome/RESULTS.md), [PROGRESS.md](PROGRESS.md), [KNOWN_ISSUES.md](KNOWN_ISSUES.md).

## Сводка по baseline

| Статус | Уникальных nodeid |
|---|---:|
| Подтверждённый PASS | **123** |
| Поддерживаемая очередь до заключительного этапа: FAIL | **21** |
| Поддерживаемая очередь до заключительного этапа: ERROR setup | **1** |
| Сценарии OLD с ошибкой перехода в боковом меню: FAIL | **4** |
| Заключительный этап | **10** |
| FIXED_PENDING_BACKEND | **9** |
| LEGACY_OUT_OF_SCOPE | **10** |
| **Всего** | **178** |

До серии сверено 109 подтверждённых PASS. Из 47 тестов прежней рабочей очереди четыре сценария пользовательских полей ЛКП уже прошли полный повтор. В серии из оставшихся 43 тестов прирост составил 9 PASS. Все пять ранее отмеченных OBSOLETE находятся вне baseline. [Исходный план](../reports/stage-recheck-20261204-chrome/plan-before.md), [JUnit полей ЛКП](../reports/custom-field-20261203/lkp-postfix-20261204.xml), [новые PASS и все nodeid](../reports/stage-recheck-20261204-chrome/RESULTS.md).

### FIXED_PENDING_BACKEND — 9

Разработчики подтвердили сбой отправки писем на STAGE. После исправления доставки полностью проверить все девять сценариев с `--domain=com`, включая получение письма и заключительный вход. Для восстановления пароля проверить также смену пароля и вход с новым паролем.

- `tests/test_registration_new.py::test_registration_new_lkp_by_expeditor_link[via_link]`
- `tests/test_registration_new.py::test_registration_new_lkp_by_lkz_link[via_link]`
- `tests/test_registration_new.py::test_registration_new_lkz_with_email1[via_link]`
- `tests/test_registration_new.py::test_reset_password_lke[without_login]`
- `tests/test_registration_new.py::test_reset_password_lkp[without_login]`
- `tests/test_registration_new.py::test_reset_password_lkz[without_login]`
- `tests/test_registration_new.py::test_simple_registration_new_lke_with_email[without_login]`
- `tests/test_registration_new.py::test_simple_registration_new_lkp_with_email[without_login]`
- `tests/test_registration_new.py::test_simple_registration_new_lkz_with_email[without_login]`

## Закрыто 2026-12-04

**G59cba91ff802 + G527aa68d492e — пользовательские поля ЛКЗ, 2 PASS**. Полные прогоны на STAGE (com) подтвердили создание, редактирование и удаление. Оба nodeid впервые учтены в сводке baseline.

- `G59cba91ff802` · `tests/test_settings_custom_lkz.py::test_one_custom_settings_lkz[lkz]` · [PASS](../reports/custom-field-20261203/lkz-one-chrome-20261204.xml)
- `G527aa68d492e` · `tests/test_settings_custom_lkz.py::test_two_custom_settings_lkz[lkz]` · [PASS](../reports/custom-field-20261203/lkz-two-chrome-20261204.xml)

**G922e00083aaa — создание пользователя ЛКП, 1 PASS**. Полный прогон с текущими правками `User` и обработчиком окна ЭПД добавил один уникальный PASS в сводку baseline.

- `tests/test_user_add_lkp.py::test_user_add_lkp[lkp]` · [PASS](../reports/user-add-lkp-20261204/full.xml)

**G2a6a1773cde8 — дополнительное соглашение с перевозчиком в ЛКЗ, 1 PASS**. Полный прогон подтвердил создание и удаление ДУ. Nodeid впервые учтён в сводке PASS.

- `tests/test_extra_agreement_add_lkz.py::test_extra_agreements_producer_add_lkz[lkz]` · [PASS](../reports/extra-agreement-producer-lkz-20261204/full.xml)

**Gf06155aa8a3a — регулярные рейсы ЛКЗ, 1 PASS.** Подтверждены фильтры названия, статуса, типа рейса, адреса подачи и доставки.

- `tests/test_filter_old_ftl.py::test_filter_regular_order_lkz[lkz]` · [PASS](../reports/nav-orders-followup-20261204/regular-lkz-fixtures/run.xml)

**G6c6e20da5d20 + G0c5b1432e84d — отложенные и регулярные рейсы ЛКЭ, 2 PASS.** В отложенных рейсах сохранена проверка номера заявки. В регулярных подтверждены фильтры для шаблона `AUTO_1X`, включая пустую выдачу по неактивному статусу.

- `tests/test_filter_old_ftl.py::test_filter_delayed_order_lke[lke]` · [PASS](../reports/nav-orders-lke-20261204/initial/run.xml)
- `tests/test_filter_old_ftl.py::test_filter_regular_order_lke[lke]` · [PASS](../reports/nav-orders-lke-20261204/initial/run.xml)

**G5fa5797d37c8 + G9c57b290519e — все FTL-рейсы OLD в ЛКЭ и ЛКЗ, 2 PASS.** По решению пользователя сокращены проверки старых фильтров с неактуальными опорными данными.

- `tests/test_filter_old_ftl.py::test_filter_order_ftl_lke[lke]` · [PASS](../reports/nav-orders-final-20261204/lke-confirmed-filters/run.xml)
- `tests/test_filter_old_ftl.py::test_filter_order_ftl_lkz[lkz]` · [PASS](../reports/nav-orders-final-20261204/without-selection-execution/run.xml)

## Разбор 46 сценариев по решению об OLD

| Категория | В исходном остатке | LEGACY_OUT_OF_SCOPE | Осталось |
|---|---:|---:|---:|
| `test_order_ftl` | 4 | 4 | 0 |
| Другие сценарии старых рейсов | 10 | 6 | 4 |
| Актуальные `test_cdr_ftl` | 8 | 0 | 8 |
| Остальной поддерживаемый функционал | 24 | 0 | 24 |
| **Всего** | **46** | **10** | **36** |

В ремонте 36 сценариев. В рабочей очереди 22 сценария поддерживаемого функционала и 4 сценария OLD с отказом в навигации. На заключительном этапе остаются 10 сценариев актуальных заявок. Отдельно 9 проверок почты после исправления STAGE. Всего в объёме работ и последующей проверки 45 nodeid.

Переходы по боковому меню должны работать, пока разделы OLD доступны пользователям. Подтверждённые ошибки локаторов исправлять и проверять открытие целевой страницы по каждой затронутой роли. Внутренние фильтры OLD имеют низкий приоритет. Для их восстановления использовать имеющиеся тестовые записи и применять только простые правки.

### `test_order_ftl` — 4

| Baseline ID | Nodeid | Статус | Основание |
|---|---|---|---|
| G782a45b7df14 | `tests/test_order_ftl.py::test_ftl_order_lke[lke]` | LEGACY_OUT_OF_SCOPE | Сценарий test_order_ftl исключён решением от 04.12.2026. |
| G68aab70fd36c | `tests/test_order_ftl.py::test_ftl_order_lkz[lkz]` | LEGACY_OUT_OF_SCOPE | Сценарий test_order_ftl исключён решением от 04.12.2026. |
| Gbea2e8cbe385 | `tests/test_order_ftl.py::test_ftl_order_republish1_lke[lke]` | LEGACY_OUT_OF_SCOPE | Сценарий test_order_ftl исключён решением от 04.12.2026. |
| G3783278bfbca | `tests/test_order_ftl.py::test_ftl_order_republish2_lke[lke]` | LEGACY_OUT_OF_SCOPE | Сценарий test_order_ftl исключён решением от 04.12.2026. |

### Другие сценарии старых рейсов — 10

| Baseline ID | Nodeid | Статус | Основание |
|---|---|---|---|
| G8dc9a3cb8371 | `tests/test_filter_old_ftl.py::test_filter_insured_order_lke[lke]` | FAIL · NAV-INSURERS | В ЛКЭ отсутствует атрибут `insurers_list_button_lke`. Проверить пункт «Страховые компании» для этой роли и исправить локатор при подтверждении. Фильтры внутри страницы имеют низкий приоритет. |
| Gb25846ecf39c | `tests/test_filter_old_ftl.py::test_filter_insured_order_lkp[lkp]` | LEGACY_OUT_OF_SCOPE | В выдаче застрахованных рейсов не найден ожидаемый рейс для стадии OLD. Нужны подтверждённые записи и статусы. |
| G0d730f89c43b | `tests/test_filter_old_ftl.py::test_filter_insured_order_lkz[lkz]` | LEGACY_OUT_OF_SCOPE | В выдаче застрахованных рейсов не найден ожидаемый рейс для стадии OLD. Нужны подтверждённые записи и статусы. |
| Gd650c692e7bc | `tests/test_filter_old_ftl.py::test_filter_old_ftl_lke[lke]` | LEGACY_OUT_OF_SCOPE | Создаёт опорную заявку OLD через API специально для фильтров. |
| G2b085664d63d | `tests/test_filter_old_ftl.py::test_filter_old_ftl_lkp[lkp]` | FAIL · NAV-LEGACY-FTL | Таймаут `ftl_active_list_button` в меню «Заявки» ЛКП. Сверить переход через «Рейсы OLD версия». Фильтры внутри страницы имеют низкий приоритет. |
| Gb171c58bb761 | `tests/test_filter_old_ftl.py::test_filter_old_ftl_lkz[lkz]` | LEGACY_OUT_OF_SCOPE | Создаёт опорную заявку OLD через API специально для фильтров. |
| G7fe8ce4f8be9 | `tests/test_filter_old_ftl.py::test_filter_order_ftl_lkp[lkp]` | LEGACY_OUT_OF_SCOPE | В выдаче всех рейсов OLD отсутствует ожидаемый опорный рейс. Понадобится сверить записи и их статусы для набора фильтров. |
| G7b0c6276fc61 | `tests/test_scenarios.py::test_scenario_one_lkz[lkz]` | LEGACY_OUT_OF_SCOPE | Сквозной процесс OLD от публикации до старых реестров. |
| Ga375c3f270d6 | `tests/test_sorting.py::test_sorting_orders_lke[lke]` | FAIL · NAV-REGISTRY | У ЛКЭ таймаут `reg_producer_create_old_list_button`. Проверить пункт старой формы реестра, его локатор и открытие целевой страницы. |
| G991ca1d8e52b | `tests/test_sorting.py::test_sorting_orders_lkp[lkp]` | FAIL · NAV-REGISTRY | У ЛКП таймаут `transport_doc_old_list_button`. Проверить пункт старых транспортных документов, его локатор и открытие целевой страницы. |

Привязка страхового договора и проверка актуальной формы реестра в боковом меню ЛКЭ остаются в поддерживаемой очереди. У четырёх сценариев OLD выше ближайшая задача — переход из меню. После правки проверять сценарий полностью. Если следующий отказ относится к внутренним фильтрам или сортировке OLD, отдельно зафиксировать результат перехода и причину оставшегося падения. PASS учитывать только по полному прогону.

## Следующие пять групп поддерживаемого функционала

1. **NAV-REGISTRY — 2.** Проверить старую форму реестра в ЛКЭ и старые транспортные документы в ЛКП. У ролей разные пункты и точки отказа.
2. **NAV-INSURERS — 1.** В ЛКЭ проверить пункт «Страховые компании», локатор и переход.
3. **NAV-LEGACY-FTL — 1.** Проверить маршрут к активным заявкам OLD в ЛКП через действующее меню.
4. **TARIFF-LUO — 3.** Сопоставить результат сохранения копии и диалог по ролям. В ЛКЭ начать с таймаута подтверждения, в ЛКП и ЛКЗ проверить переход в список.
5. **TARIFF-FTL-CC — 2.** Проверить ответ на сохранение копии «Город — Город» в ЛКП и ЛКЗ и наличие диалога.

Далее TARIFF-FTL-ML, TARIFF-LTL-ADD и FILTER-REQUESTS по точкам отказа из рабочей очереди. Создание заявок для проверки фильтров относится к заключительному этапу.

### Рабочая очередь поддерживаемого функционала — 22

| Группа | Тестов | Свежие наблюдения и следующий шаг |
|---|---:|---|
| TARIFF-LUO · Сохранение копии ЛУО | 3 | В ЛКЭ таймаут кнопки подтверждения, в ЛКП и ЛКЗ не появился ожидаемый экран списка. Формы копирования открыты, дайджесты показывают кнопку OK. Сверить текст диалога и ответ сохранения по ролям. |
| TARIFF-FTL-CC · Подтверждение копии FTL «Город — Город» | 2 | В ЛКП и ЛКЗ после сохранения форма остаётся открытой, confirm_button недоступна. Проверить ответ на сохранение и наличие диалога. Прежняя ошибка определения города в этой серии не установлена. |
| TARIFF-FTL-ML · Подтверждение копии FTL «Пробег» в ЛКЭ | 1 | Таймаут confirm_button на форме копирования. Сверить состояние редактора тарифной сетки и ответ сохранения. ЛКП и ЛКЗ прошли эту серию. |
| TARIFF-LTL-ADD · Результат создания LTL в ЛКЗ | 1 | Таймаут элемента с ожидаемым результатом сохранения на форме создания, в дайджесте видна кнопка OK. Установить текст диалога и итог запроса. |
| FILTER-REQUESTS · Выдача фильтров новых заявок | 3 | В ЛКЭ не выполнена отрицательная проверка, в ЛКП отсутствует ожидаемая запись, в ЛКЗ недоступен request_status. Сопоставить тестовые записи, параметры фильтров и доступность поля по каждой роли. |
| FILTER-USERS · Фильтры пользователей ЛКЭ и ЛКП | 2 | В ЛКЭ недоступна опция подразделения, в ЛКП отсутствует ожидаемый пользователь. Проверить опорные записи и применение фильтра. |
| FILTER-CARGO · Фильтр типа грузоместа в ЛКЗ | 1 | После выбора типа отсутствует ожидаемая запись. Проверить её наличие и поля фильтра. |
| FILTER-NEGATIVE · Отрицательные проверки в ЛКЗ | 2 | Проверка отсутствия текста падает в списке заданий и в настройках ответственного. Определить источник текста в каждом сценарии и проверить состояние фильтра или прав; общий дефект не установлен. |
| CARGO-FORM · Грузоместа ЛКЭ | 2 | Собственное ГМ: reset_button ищется на форме создания. Внутреннее ГМ: код ТН ВЭД отсутствует после сохранения и перезагрузки. Сверить переход в список и сохранение кода как два независимых отказа. |
| INSURANCE-CONTRACT · Привязка страхового договора в ЛКП | 1 | Таймаут insurance_contract_select_lkp в настройках контрагента. Проверить наличие и доступность нужного тестового договора в списке. |
| PERSONAL-SETTINGS · Верхнее меню и личные настройки | 2 | В ЛКЭ недоступен clients_list_button, в ЛКЗ недоступна опция «Заявки». Сверить меню и права каждой роли. |
| REGISTRY-HEADING · Заголовок формы реестра ЛКЭ | 1 | Вместо «Формирование реестров от Подрядчика» заголовок «Формирование реестров от Перевозчика». Сверить требования и выбранный маршрут. |
| SETUP-LKZ · Подготовка сценария фильтра пользователей ЛКЗ | 1 | В base_test_with_login таймаут sidebar_button через 17 с. Тело теста не началось. Отдельно проверить состояние кабинета после авторизации. |

| Группа | Точный nodeid | Последний результат |
|---|---|---|
| TARIFF-LUO | `tests/test_tariff_edit_lke.py::test_tariff_luo_copy_lke[lke]` | FAIL |
| TARIFF-LUO | `tests/test_tariff_edit_lkp.py::test_tariff_luo_copy_lkp[lkp]` | FAIL |
| TARIFF-LUO | `tests/test_tariff_edit_lkz.py::test_tariff_luo_copy_lkz[lkz]` | FAIL |
| TARIFF-FTL-CC | `tests/test_tariff_edit_lkp.py::test_tariff_ftl_cc_copy_lkp[lkp]` | FAIL |
| TARIFF-FTL-CC | `tests/test_tariff_edit_lkz.py::test_tariff_ftl_cc_copy_lkz[lkz]` | FAIL |
| TARIFF-FTL-ML | `tests/test_tariff_edit_lke.py::test_ftl_ml_tariff_copy_lke[lke]` | FAIL |
| TARIFF-LTL-ADD | `tests/test_tariff_ltl_add_lkz.py::test_ltl_tariff_add_lkz[lkz]` | FAIL |
| FILTER-REQUESTS | `tests/test_filter_new_ftl.py::test_filters_new_ftl_lke[lke]` | FAIL |
| FILTER-REQUESTS | `tests/test_filter_new_ftl.py::test_filters_new_ftl_lkp[lkp]` | FAIL |
| FILTER-REQUESTS | `tests/test_filter_new_ftl.py::test_filters_new_ftl_lkz[lkz]` | FAIL |
| FILTER-USERS | `tests/test_filter_lke.py::test_filter_users_lke[lke]` | FAIL |
| FILTER-USERS | `tests/test_filter_lkp.py::test_filter_users_lkp[lkp]` | FAIL |
| FILTER-CARGO | `tests/test_filter_lkz.py::test_filter_gm_lkz[lkz]` | FAIL |
| FILTER-NEGATIVE | `tests/test_filter_lkz.py::test_filter_assignment2_lkz[lkz]` | FAIL |
| FILTER-NEGATIVE | `tests/test_filter_lkz.py::test_filter_user_responsible_lkz[lkz]` | FAIL |
| CARGO-FORM | `tests/test_cargo_place_edit.py::test_cargo_place_edit_inner_lke[lke]` | FAIL |
| CARGO-FORM | `tests/test_cargo_place_edit.py::test_cargo_place_edit_own_lke[lke]` | FAIL |
| INSURANCE-CONTRACT | `tests/test_insurance_operations.py::test_insurance_contract_attach_lkp[lkp]` | FAIL |
| PERSONAL-SETTINGS | `tests/test_topbar.py::test_topbar_lke[lke]` | FAIL |
| PERSONAL-SETTINGS | `tests/test_topbar.py::test_topbar_lkz[lkz]` | FAIL |
| REGISTRY-HEADING | `tests/test_sidebar.py::test_sidebar_lke[lke]` | FAIL |
| SETUP-LKZ | `tests/test_filter_lkz.py::test_filter_users_lkz[lkz]` | ERROR setup |

[Отчёт серии с доказательствами](../reports/stage-recheck-20261204-chrome/RESULTS.md).

## Заключительный этап — 10 сценариев создания и обработки заявок

Сначала подтвердить свои тестовые сущности и адресатов на STAGE. В этом этапе приоритет у актуальных `test_cdr_ftl`.

### Актуальные `test_cdr_ftl` — 8

**G859e4dc9a9c6 + Ga47a903232f1 — 5** · `cdr_ftl_page.AddCdr` · сложная. В форме создания FTL отсутствует селектор адреса, в LTL отсутствует кнопка нового ГМ. Проверить данные и переключение формы для каждого типа.

- `G859e4dc9a9c6` · `tests/test_cdr_ftl.py::test_add_new_ftl_lkz_asr[lkz]` · первичный ремонт
- `G859e4dc9a9c6` · `tests/test_cdr_ftl.py::test_add_new_ftl_lkz_dop[lkz]` · первичный ремонт
- `G859e4dc9a9c6` · `tests/test_cdr_ftl.py::test_add_new_ftl_lkz_lke[lkz]` · первичный ремонт
- `G859e4dc9a9c6` · `tests/test_cdr_ftl.py::test_add_new_ftl_lkz_lkp[lkz]` · первичный ремонт
- `Ga47a903232f1` · `tests/test_cdr_ftl.py::test_add_new_ltl_lkz[lkz]` · первичный ремонт

**Gb3efca1be6f8 — 3** · `cdr_ftl_page.AddCdr` · сложная. В списке заявок не найден элемент открытия для подтверждения, доставки и перепубликации. Проверить создание, права, состояния и поиск записи по ID.

- `tests/test_cdr_ftl.py::test_confirm_new_ftl_lke_lkp[lkp]` · первичный ремонт
- `tests/test_cdr_ftl.py::test_lkp_confirm_delivery[lkp]` · первичный ремонт
- `tests/test_cdr_ftl.py::test_republishing_new_ftl_lke_lkp[lke]` · первичный ремонт

### Остальной поддерживаемый функционал — 2

**G4656eb694bdb — 2** · `cargo_place_add_page.CargoPlaceAdd` · сложная. Создание без публикации остановилось в setup под модальным слоем. Перепубликация отложена до подтверждения тестовых получателей.

- `tests/test_request_ftl_add.py::test_ftl_request_no_publish_add_lkz[lkz]` · ранее ERROR
- `tests/test_request_ftl_add.py::test_ftl_request_republish_lke[lke]` · ранее диагностирован / NOT RUN

## Проверка и учёт

Для каждой группы сначала проверить представителя, затем последовательно выполнить оставшиеся точные nodeid и связанные ранее зелёные сценарии на STAGE (`--domain=com`). Полный PASS требует успешных setup, тела и teardown. После двух неудачных попыток устранения одной причины зафиксировать BLOCKED или NEEDS HUMAN с доказательствами. После каждой группы обновлять PROGRESS, а открытые блокеры и вопросы контракта фиксировать в KNOWN_ISSUES. Полный регресс запускать только по команде пользователя.

</details>
