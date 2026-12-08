# Прогресс

## TOPBAR-LKE-NAV и TOPBAR-LKZ-OPTION — 08.12.2026

| Группа | Baseline | Точный nodeid | Регресс 06.12 | Точечный итог |
|---|---|---|---|---|
| TOPBAR-LKE-NAV | `Ge823f8bdf37c` | `tests/test_topbar.py::test_topbar_lke[lke]` | FAIL | [PASS](../reports/topbar-20261208/lke-final.xml) |
| TOPBAR-LKZ-OPTION | `G212415764e83` | `tests/test_topbar.py::test_topbar_lkz[lkz]` | FAIL | BLOCKED · [FAIL в pytest](../reports/topbar-20261208/lkz-pin-check.xml) |

[JUnit регресса 06.12](../reports/full-regress-20261206.xml), [исходные JSON и скриншоты](../reports/topbar-20261208/before/).

**ЛКЭ.** Исторический `clients_list_button` дал одно скрытое совпадение. Наведение на актуальную вкладку не открыло пункт в первом свежем прогоне. Клик по вкладке, найденной по подписи, открыл меню. Заказчики найдены по `clients`. Исходная проверка реестров сохранена в разделе «Реестры → Реестры для ГВ». «Документы ЭПД → ЭЗЗ» и «Справочники → Адреса» также подтверждены точными заголовками. Все добавленные на время прогона пункты сняты. [DOM меню](../reports/topbar-20261208/markup-retry.log), [первый прогон](../reports/topbar-20261208/lke-first.xml), [первый PASS](../reports/topbar-20261208/lke-click.xml).

**ЛКЗ.** Подтверждены «Мониторинг FTL Заявок» → `/request-monitor` и «Задания» → `/shipment-tasks/list` в верхнем меню. «Новая Заявка → Заявка на доставку груза» и «Заявки → Заявки на доставку Груза» открылись штатно через боковое меню с проверкой заголовков. Форма открывалась без сохранения. Настройки мониторинга и заданий восстановлены. Последняя проверка закрепления «Заявок» воспроизводит отсутствие точной опции в раскрытом списке на `/settings/personal`. Ожидание закрепления сохранено. Для снятия блокера нужно подтверждение продуктового контракта для ЛКЗ. [Актуальные опции](../reports/topbar-20261208/options.log), [маршруты](../reports/topbar-20261208/lkz-routes.log), [разметка бокового меню](../reports/topbar-20261208/lkz-sidebar-trigger.log).

Изменены `pages/topbar.py`, `pages/sidebar.py`, `tests/test_topbar.py`. Переиспользованы штатные клики и проверки заголовков. Выбор и снятие закреплений проверяются с явными ожиданиями и перезагрузкой. Снятие применяется к пунктам, добавленным сценарием.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
.\.venv\Scripts\python.exe -m pytest 'tests/test_topbar.py::test_topbar_lkz[lkz]' --domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no -o junit_logging=system-out --junitxml=reports/topbar-20261208/lkz-pin-check.xml
.\.venv\Scripts\python.exe -m pytest 'tests/test_topbar.py::test_topbar_lke[lke]' --domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no -o junit_logging=system-out --junitxml=reports/topbar-20261208/lke-final.xml
```

Итог по двум уникальным nodeid — **1 PASS, 1 BLOCKED, 0 ERROR, 0 NOT RUN**. Один фактический FAIL pytest соответствует блокеру. Уникальный прирост baseline **+1**, подтверждено **128 из 178**.

**Повторная сверка ЛКЗ 08.12.2026.** По просьбе пользователя открыли список закреплений в отдельной сессии на `client.vezubr.com/settings/personal`. Видны девять вариантов, включая «Мониторинг FTL Заявок», точных совпадений «Заявки» — 0. На пользовательском скриншоте видны выбранные пункты при закрытом списке. Повторная сверка выполнена без изменения настроек. [Свежий журнал](../reports/topbar-20261208/lkz-manual-followup.log).

## CARGO-OWN-RESET и CARGO-INNER-TNVED — 08.12.2026

| Группа | Baseline | Точный nodeid | Регресс 06.12 | Точечный итог |
|---|---|---|---|---|
| CARGO-OWN-RESET | G94ffe54d2f92 | `tests/test_cargo_place_edit.py::test_cargo_place_edit_own_lke[lke]` | FAIL | BLOCKED |
| CARGO-INNER-TNVED | G4656eb694bdb | `tests/test_cargo_place_edit.py::test_cargo_place_edit_inner_lke[lke]` | FAIL | PASS |

[JUnit от 06.12](../reports/full-regress-20261206.xml), [сохранённые JSON и скриншоты от 06.12](../reports/cargo-edit-20261208/before/), [первичная диагностика подтверждения создания](#g4656eb694bdb--подтверждение-создания-грузоместа-2026-12-01).

**Собственное ГМ.** Существующий `add_full_cargo_place_lke_error` проверяет точный текст «Клиент не найден». После закрытия диалога в повторе осталась форма `/cargoPlaces/add`, где у `reset_button` ноль совпадений. При попытке использовать созданное сценарием ГМ Auto LKZ (`ГМ-20261208080011`) клик по подписи вложения перехвачен контейнером поля. Отдельная кнопка «Вложенные Задания, шт» имеет класс `vz-form-item disabled` на пустой и заполненной формах. Playwright перенаправил на вход. Авторизованная диагностика выполнена через Selenium. Пробную ветку с вложением сняли. Собственная карточка не создана, проверка её реквизитов недоступна. Для продолжения владелец продукта или тестовых данных должен подтвердить штатный способ создания собственного ГМ с вложением для Auto LKE. [Повтор исходной ветки](../reports/cargo-edit-20261208/own.xml), [состояние после ошибки](../reports/cargo-edit-20261208/own.json), [попытка выбрать вложение](../reports/cargo-edit-20261208/own-nested.xml), [состояние кнопки](../reports/cargo-edit-20261208/own-nested.json).

**Внутреннее ГМ.** Скриншот 06.12 показывает пустой код в открытой после перезагрузки карточке №87172. Первая попытка открыть точную строку в свежем списке вернула две ссылки: номер строки «1» и штрихкод. Теперь выбирается единственная ссылка с точным штрихкодом созданного ГМ и проверяется значение штрихкода в карточке. В `pages/cargo_place_add_page.py` добавлен локатор поля по подписи. В `tests/test_cargo_place_edit.py` переиспользуются создание внутреннего ГМ, генератор чисел и ввод. До сохранения проверяется ввод, а после открытия того же URL сверяются количество, вес, объём, стоимость без НДС и код ТНВЭД. Старый XPath кода на текущей форме указывает на «Код ТНВЭД». Историческую причину пустого значения установить не удалось. [Первый прогон](../reports/cargo-edit-20261208/inner.xml), [проверка старого XPath и первый PASS](../reports/cargo-edit-20261208/inner-final.xml).

Запуски на STAGE (com), обычный Chrome, `HEADLESS=false`, `USE_SELENOID=false`. Повторов pytest и параллельных тестов в серии не было.

```powershell
$own = 'tests/test_cargo_place_edit.py::test_cargo_place_edit_own_lke[lke]'
$inner = 'tests/test_cargo_place_edit.py::test_cargo_place_edit_inner_lke[lke]'
$innerAdd = 'tests/test_cargo_place_add.py::test_cargo_place_inner_add_lke[lke]'
$ownAdd = 'tests/test_cargo_place_add.py::test_cargo_place_own_add_lke[lke]'
$r = 'reports/cargo-edit-20261208'
.\.venv\Scripts\python.exe -m pytest $own --domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no --junitxml="$r/own.xml"
.\.venv\Scripts\python.exe -m pytest $inner --domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no --junitxml="$r/inner.xml"
.\.venv\Scripts\python.exe -m pytest $inner --domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no -o junit_logging=system-out --junitxml="$r/inner-final.xml"
.\.venv\Scripts\python.exe -m pytest $own --domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no -o junit_logging=system-out --junitxml="$r/own-nested.xml"
.\.venv\Scripts\python.exe -m pytest $inner $innerAdd $ownAdd --domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no -o junit_logging=system-out --junitxml="$r/final.xml"
```

По целевым nodeid **1 PASS, 1 BLOCKED, 0 FAIL в рабочей очереди, 0 ERROR, 0 NOT RUN**. Оба ранее зелёных контроля создания прошли полностью. Контроль собственного ГМ подтвердил ожидаемую ошибку «Клиент не найден». Проверка процессов после финальной серии не обнаружила новых Chrome или ChromeDriver. Прирост **+1**, подтверждено **127 из 178** исходных nodeid. [Финальный JUnit, 3 PASS](../reports/cargo-edit-20261208/final.xml).

## FILTER-RESPONSIBLE-NEGATIVE — 08.12.2026

Baseline `Gd4f8361d70d8`, `tests/test_filter_lkz.py::test_filter_user_responsible_lkz[lkz]`. PLAN и JUnit 06.12 фиксировали FAIL на отсутствии «Перевозчик». После фильтра ИНН `68` подтверждены две строки подрядчиков, включая Auto LKP (6883106209). В HTML вне окна сохранился скрытый пункт меню «Перевозчик». После поиска по названию «перевоз» подтверждена строка с ИНН 5009112893. ИНН 5178860124 и остальные отрицательные опоры подтверждены в выдаче после сброса. [Диагностика таблицы и меню](../reports/filter-targets-20261208/responsible-probe.log).

В `pages/contractor_list_page.py` и `tests/test_filter_lkz.py` проверки ограничены таблицей окна назначения. Совпадение названия и полного ИНН проверяется в одной строке. Тест ждёт исчезновения отрицательных опор после ввода и их возврата после сброса, затем закрывает окно кнопкой «Отмена».

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
.\.venv\Scripts\python.exe -m pytest 'tests/test_filter_lkz.py::test_filter_user_responsible_lkz[lkz]' --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/filter-targets-20261208/responsible.xml
```

Финал: **1 PASS, 0 FAIL, 0 ERROR, 0 BLOCKED, 0 NOT RUN**. Прирост группы **+1**. Все три целевых сценария и два связанных контроля прошли полностью на STAGE (com). Суммарный прирост **+3**, подтверждено **126 из 178** исходных nodeid. Все три целевые группы сняты с рабочей очереди. Следующий шаг — выбрать следующую группу из актуального PLAN. [Финальный JUnit](../reports/filter-targets-20261208/responsible.xml).

## FILTER-SHIPMENT-NEGATIVE — 08.12.2026

Baseline `Ge618c8d615f7`, `tests/test_filter_lkz.py::test_filter_assignment2_lkz[lkz]`. PLAN и JUnit 06.12 фиксировали FAIL на отсутствии текста «2946». В свежей выдаче два разных задания №2946 имеют статус «Создано». Строка с ключом `019ffa21-b17c-7224-a5f3-45a971ac1492` соответствует ВЛК, одноимённая отрицательная опора `019e40e1-ae69-7015-9070-6dcc1c905180` имеет другой идентификатор адреса и исключается. Подтверждены положительные №2439 и №86412987, отрицательные «Очень важное» и №567567. [Сверка ключей, статусов и адресов](../reports/filter-targets-20261208/shipment-keys.log).

В `pages/filters_gm_lkz_lke_page.py` и `tests/test_filter_lkz.py` использованы точные видимые строки по ключу и номеру по аналогии с FILTER-CARGO-TYPE. Тест ждёт исчезновения неподходящих строк, присутствия подходящих и возврата отрицательных опор после сброса.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
.\.venv\Scripts\python.exe -m pytest 'tests/test_filter_lkz.py::test_filter_assignment2_lkz[lkz]' --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/filter-targets-20261208/shipment.xml
```

Финал: **1 PASS, 0 FAIL, 0 ERROR, 0 BLOCKED, 0 NOT RUN**. Прирост **+1**, подтверждено **125 из 178**. Следующая целевая группа — FILTER-RESPONSIBLE-NEGATIVE. [Финальный JUnit](../reports/filter-targets-20261208/shipment.xml).

## FILTER-USERS-SUBDIVISION — 08.12.2026

Baseline `G57b0897eb5ad`, `tests/test_filter_lke.py::test_filter_users_lke[lke]`. PLAN и JUnit 06.12 фиксировали FAIL. Сохранённый JSON показывает 0 совпадений «второе подразделение». Из двух доступных вариантов `AUTO_Test` вернул 0 строк, `AUTO_math` — одну тестовую запись №11375. Её почта подтверждена отдельным поиском. Две исходные отрицательные опоры найдены отдельным поиском по телефону и исключены фильтром подразделения. Два положительных значения теперь проверяют почту и телефон одной записи, поскольку в подразделении одна строка. [Артефакты 06.12](../reports/filter-targets-20261208/before/), [сверка опор](../reports/filter-targets-20261208/units-references.log).

В `tests/test_filter_lke.py` и `pages/profile_page.py` переиспользовано ожидание обновления строк, обход страниц и ожидание сброса из FILTER-USERS-RESULT. Первый полный прогон подтвердил проверки подразделения и группы, но упал на сбросе фильтра из-за открытого дерева групп. Тест закрывает его фокусом на поле ФИО и ждёт исчезновения дерева перед сбросом. [Первый прогон](../reports/filter-targets-20261208/users.xml).

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
.\.venv\Scripts\python.exe -m pytest 'tests/test_filter_lke.py::test_filter_users_lke[lke]' 'tests/test_filter_lkp.py::test_filter_users_lkp[lkp]' 'tests/test_filter_lkz.py::test_filter_users_lkz[lkz]' --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/filter-targets-20261208/users-final.xml
```

Финал: **3 PASS, 0 FAIL, 0 ERROR, 0 BLOCKED, 0 NOT RUN**. Один целевой PASS и два ранее учтённых контрольных PASS, прирост **+1**, подтверждено **124 из 178**. Следующая целевая группа — FILTER-SHIPMENT-NEGATIVE. [Финальный JUnit](../reports/filter-targets-20261208/users-final.xml).

## TARIFF-FTL-ML — Playwright, 07.12.2026

В авторизованной сессии ЛКЭ собственный исходник №26789 создан через UI. Сетка показала по 100 ₽ для каждой услуги, запрос передал три целых значения по 10000 копеек и получил HTTP 200.

В форме копии проверены три ячейки строки ТС «5т / 36м3 / 15пал.», столбцы 3–5. В каждой открывается видимый активный `input[role=spinbutton]` внутри ожидаемой ячейки, без `disabled` и `readonly`. В поле отображался ввод 200 ₽, но `aria-valuenow` оставался 100. После Tab и Enter сетка показывала 100 ₽. Два нажатия ArrowUp также не изменили цену. Playwright отправил те же три значения по 10000.34 копейки, что и Selenium. Сервер вернул HTTP 400 для `serviceCosts[0..2].costPerService`. [Структура поля и сетевые данные](../reports/ftl-ml-copy-20261207/reopen/playwright.json).

В открытом браузере подготовлена отдельная форма ручного копирования исходника №26789. Сравнение с ручной последовательностью и её запросом ожидает результата. Подтверждённого способа фиксации 200 ₽ для переноса в Selenium пока нет.

## TARIFF-FTL-ML — повторная проверка 100 → 200, 07.12.2026

Целевой baseline nodeid `tests/test_tariff_edit_lke.py::test_ftl_ml_tariff_copy_lke[lke]` (G236056ba3c54) повторно открыт по сообщению пользователя об успешном ручном копировании. Статус **BLOCKED** относится к автоматизированному сценарию. Дефект frontend по этому сравнению не установлен.

В `helpers/tariff_setup.py` добавлена возможность задать цену собственного исходника. В `pages/tariff_ftl_add_page.py` редактор для «Пробега» выбирает точную ячейку, устанавливает фокус, выделяет Ctrl+A, вводит цену через `send_keys` и читает сетку после закрытия поля. В `tests/test_tariff_edit_lke.py` заданы 100 ₽ для исходника и 200 ₽ для копии. Проверки диалога, наличия исходника, отдельной копии и цен при её повторном открытии сохранены. Для сравнения сетевых запросов сохранение выполняется и при расхождении цены в сетке, а проверки требуют ожидаемых цен для PASS.

| Выход из поля | Исходник | Создание, каждая из 3 услуг | Копия, каждая из 3 услуг | Ответ копирования |
|---|---:|---|---|---|
| Tab | 26786 | 100 ₽ в поле и сетке, 10000 коп. в запросе, HTTP 200 | 200 ₽ в поле, 100 ₽ в сетке, 10000.34 коп. в запросе | HTTP 400 · [лог](../reports/ftl-ml-copy-20261207/reopen/tab.log) · [JUnit](../reports/ftl-ml-copy-20261207/reopen/tab.xml) |
| Клик в название тарифа | 26787 | 100 ₽ в поле и сетке, 10000 коп. в запросе, HTTP 200 | 200 ₽ в поле, 100 ₽ в сетке, 10000.34 коп. в запросе | HTTP 400 · [лог](../reports/ftl-ml-copy-20261207/reopen/outside.log) · [JUnit](../reports/ftl-ml-copy-20261207/reopen/outside.xml) |

В обоих запросах `POST /v1/api/tariffs/create/mileage-point-downtime` ожидаемые 20000 копеек для `serviceCosts[0..2].costPerService` не появились. Сервер указал эти три поля и вернул ошибки целочисленной валидации. Минимальная стоимость после попытки ввода 200 ₽ осталась 100 ₽ в сетке и 10000 копеек в `baseWorkCosts[0].cost`. Пробег, число адресов и минуты в запросе обновились. Запросы считывались через Chrome, без изменения payload. Копии не создались, исходники №26786 и №26787 не удалялись.

Отдельная сессия Playwright MCP при открытии собственного исходника №26787 перенаправилась на форму входа. Сетевой запрос из ручной сессии пока отсутствует. Для сравнения нужна авторизованная сессия ЛКЭ и последовательность действий успешной ручной проверки.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
$runDir = 'reports/ftl-ml-copy-20261207/reopen'
$env:PYTHONPATH = (Resolve-Path $runDir).Path
$target = 'tests/test_tariff_edit_lke.py::test_ftl_ml_tariff_copy_lke[lke]'
.\.venv\Scripts\python.exe -m pytest $target --domain=com -q --tb=short -o addopts= --reruns 0 -s -p ftl_ml_reopen --junitxml="$runDir/tab.xml"
.\.venv\Scripts\python.exe -m pytest $target --domain=com -q --tb=short -o addopts= --reruns 0 -s -p ftl_ml_reopen --junitxml="$runDir/outside.xml"
.\.venv\Scripts\python.exe -m pytest 'tests/test_tariff_ftl_add_lkz.py::test_ftl_ml_tariff_add_lkz[lkz]' --domain=com -q --tb=short -o addopts= --reruns 0 -s -p ftl_ml_reopen --junitxml="$runDir/control-lkz.xml"
```

Целевой итог — 0 PASS, 1 BLOCKED после двух FAIL, 0 ERROR, 0 NOT RUN. Контроль создания в ЛКЗ с прежним вызовом помощника — **PASS**, №26788. [Контроль](../reports/ftl-ml-copy-20261207/reopen/control-lkz.xml). Chrome и ChromeDriver завершились во всех трёх запусках. Прирост baseline 0, подтверждено 123 из 178.

## TARIFF-FTL-ML — 07.12.2026

Исторический результат до повторной проверки с фиксированными ценами и уточнения пользователя о ручном копировании.

Целевой baseline nodeid `tests/test_tariff_edit_lke.py::test_ftl_ml_tariff_copy_lke[lke]` (G236056ba3c54) — **BLOCKED**. В регрессе от 06.12 на `/tariffs/copy/26725` у `confirm_button` было 0 совпадений, форма копирования оставалась открытой. [JUnit регресса](../reports/full-regress-20261206.xml), [сохранённые JSON и скриншот](../reports/ftl-ml-copy-20261207/before/).

В `tests/test_tariff_edit_lke.py` сценарий создаёт собственный тариф «Пробег» существующим методом, открывает его по точному уникальному имени и подтверждает каждую из трёх ячеек в строке ТС существующим редактором. Ввод минимальной стоимости, пробега, количества адресов и минут сохранён. Успешная ветка проверяет сообщение о создании, выбирает «Нет», сверяет прежнюю ссылку исходника и отдельную ссылку копии, затем повторно открывает копию и проверяет три цены. Эта ветка остаётся непроверенной из-за отказа сервера. Для диагностики использован наблюдатель `reports/ftl-ml-copy-20261207/ftl_ml_observe.py`, который читает события Chrome без изменения запроса.

| Прогон | Исходник | Создание, `costPerService` в копейках | Копирование, те же поля | Итог |
|---|---:|---|---|---|
| Прежний способ ввода на собственном исходнике | 26783 | 3300 / 270400 / 5600 | 3300.1 / 270399.58 / 5599.8 | FAIL · [JUnit](../reports/ftl-ml-copy-20261207/first.xml) · [запрос и UI](../reports/ftl-ml-copy-20261207/first.log) |
| Три отдельные ячейки и Enter | 26784 | 3200 / 123800 / 4100 | 3200.06 / 123799.5 / 4100.42 | FAIL · [JUnit](../reports/ftl-ml-copy-20261207/second.xml) · [запрос и UI](../reports/ftl-ml-copy-20261207/second.log) |

Оба создания вернули HTTP 200. Оба запроса копирования `POST /v1/api/tariffs/create/mileage-point-downtime` вернули HTTP 400 для `serviceCosts[0..2].costPerService`. Сетка показывала исходные цены, диалог ошибки содержал три сообщения о недопустимом целом числе. Поэтому диалог сохранения исходника не появился. Во втором прогоне `baseWorkCosts[0].cost` остался 275300 копеек после ввода 3998 ₽, а пробег, адреса и минуты изменились с 29 / 3 / 42 на 20 / 4 / 25. Для исходников №26783 и №26784 удаление не выполнялось. Контроль `tests/test_tariff_ftl_add_lke.py::test_ftl_ml_tariff_add_lke[lke]` — **PASS**, создан №26785. [Контрольный JUnit](../reports/ftl-ml-copy-20261207/control.xml), [запрос контроля](../reports/ftl-ml-copy-20261207/control.log).

```powershell
$env:HEADLESS = 'false'
$env:PYTHONPATH = (Resolve-Path 'reports/ftl-ml-copy-20261207').Path
$target = 'tests/test_tariff_edit_lke.py::test_ftl_ml_tariff_copy_lke[lke]'
.\.venv\Scripts\python.exe -m pytest $target --domain=com -q --tb=short -o addopts= --reruns 0 -s -p ftl_ml_observe --junitxml=reports/ftl-ml-copy-20261207/first.xml
.\.venv\Scripts\python.exe -m pytest $target --domain=com -q --tb=short -o addopts= --reruns 0 -s -p ftl_ml_observe --junitxml=reports/ftl-ml-copy-20261207/second.xml
.\.venv\Scripts\python.exe -m pytest 'tests/test_tariff_ftl_add_lke.py::test_ftl_ml_tariff_add_lke[lke]' --domain=com -q --tb=short -o addopts= --reruns 0 -s -p ftl_ml_observe --junitxml=reports/ftl-ml-copy-20261207/control.xml
```

Итог по уникальным целям: 0 PASS, 1 BLOCKED после двух FAIL, 0 ERROR, 0 NOT RUN. Прирост baseline 0, остаётся 123 из 178. Во всех трёх прогонах ChromeDriver завершился с кодом 0, наблюдавшиеся процессы Chrome закрылись. Повторить полный целевой тест после исправления редактора цен и запроса копирования. Сверить также минимальную стоимость и её параметры в сохранённой копии.

## FILTER-USERS-RESULT — 07.12.2026

STAGE (com), два baseline nodeid `G880409209f52` (ЛКП) и `G340c7ec83421` (ЛКЗ). В регрессе от 06.12 ЛКП упал на проверке ФИО, ЛКЗ — на почтовом фильтре. [JUnit регресса](../reports/full-regress-20261206.xml), [сохранённые JSON и скриншоты](../reports/users-result-20261207/before/).

В ЛКП отдельный поиск по ФИО и почте для прежней опоры сценария ФИО и проверка прежней почтовой опоры дали пустую выдачу. Опорная запись для типа «Пользователь» найдена на второй странице, строки 101–139. В «Базе» видно три записи, включая две используемые теперь опоры. В ЛКЗ прежняя почтовая опора также дала пустую выдачу, альтернативная тестовая запись найдена и проверена по телефону и почте. «Альфа» и «Бета» доступны и возвращают три и две строки соответственно. [ЛКП, отдельные запросы](../reports/users-result-20261207/lkp-references.log), [ЛКЗ, проверка подразделений](../reports/users-result-20261207/lkz-probe.log), [ЛКЗ, подтверждение почтовой опоры](../reports/users-result-20261207/lkz-columns.log).

Первые полные прогоны показали `ElementNotInteractableException` на вводе ФИО. Ожидание обёртки Ant Design не устранило отказ. Проверка точки над полем в обеих ролях выявила закрывающийся диалог `fade modal`. PageObject ждёт невидимость именно этого диалога. [ЛКП](../reports/users-result-20261207/lkp-interaction.log), [ЛКЗ](../reports/users-result-20261207/lkz-interaction.log).

Изменены `pages/profile_page.py`, `tests/test_filter_lkp.py` и `tests/test_filter_lkz.py`. Как в FILTER-CARGO-TYPE, проверки ограничены обновившимися строками выдачи. PageObject ждёт изменения ключей строк или появления пустой выдачи, проверяет все страницы и ждёт обновления после сброса. Для исчезнувших опор взяты подтверждённые записи, а положительная проверка офисной роли в ЛКП проверяет видимое значение роли. Прежние категории и исключения неподходящих пользователей покрыты.

| Точный nodeid | Итог | JUnit |
|---|---|---|
| `tests/test_filter_lkp.py::test_filter_users_lkp[lkp]` | PASS, 70,88 с | [ЛКП](../reports/users-result-20261207/lkp-third.xml) |
| `tests/test_filter_lkz.py::test_filter_users_lkz[lkz]` | PASS, 55,81 с | [ЛКЗ](../reports/users-result-20261207/lkz-third.xml) |

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
.\.venv\Scripts\python.exe -m pytest 'tests/test_filter_lkp.py::test_filter_users_lkp[lkp]' --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/users-result-20261207/lkp-third.xml
.\.venv\Scripts\python.exe -m pytest 'tests/test_filter_lkz.py::test_filter_users_lkz[lkz]' --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/users-result-20261207/lkz-third.xml
```

Итог по группе — **2 PASS, 0 FAIL, 0 ERROR, 0 BLOCKED, 0 NOT RUN**. Прирост **+2 уникальных baseline nodeid**, подтверждено **123 из 178**. Следующая по PLAN группа — TARIFF-FTL-ML.

Оба ранее зелёных контроля поиска созданного пользователя и редактирования прошли полностью. Контроли не увеличивают прирост baseline.

| Точный nodeid | Итог | JUnit |
|---|---|---|
| `tests/test_user_edit_lkp.py::test_user_edit_lkp[lkp]` | PASS | [ЛКП](../reports/users-result-20261207/lkp-control.xml) |
| `tests/test_user_edit_lkz.py::test_user_edit_lkz[lkz]` | PASS | [ЛКЗ](../reports/users-result-20261207/lkz-control.xml) |

```powershell
.\.venv\Scripts\python.exe -m pytest 'tests/test_user_edit_lkp.py::test_user_edit_lkp[lkp]' --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/users-result-20261207/lkp-control.xml
.\.venv\Scripts\python.exe -m pytest 'tests/test_user_edit_lkz.py::test_user_edit_lkz[lkz]' --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/users-result-20261207/lkz-control.xml
```

## USER-CONTRACTOR — 07.12.2026

STAGE (com), baseline `G7c2d010c495e`. Целевой nodeid `tests/test_user_operations_lke.py::test_user_contractor_lke[lke]`. Этот сценарий проходил 04.12 и снова упал 06.12. В [JUnit регресса](../reports/full-regress-20261206.xml) и [сохранённых JSON и скриншоте](../reports/user-contractor-20261207/before/) остановка в карточке пользователя №10410. Позиционный XPath `first_producer_on_checkbox` дал 0 совпадений.

В локальном Chrome до фильтрации в окне назначения были строки с доступными чекбоксами. После поиска «Auto LKP» и отдельно по ИНН 6883106209 список не содержал строк с чекбоксами. После отмены окна и выбора роли «Подрядчик» запись также не найдена среди действующих назначений этого пользователя. В справочнике ЛКЭ после поиска «Auto LKP» видна ссылка с точным ИНН. Причина исключения из окна назначения требует сверки условий отбора. [Диагностика таблицы](../reports/user-contractor-20261207/probe-table.log), [проверка по ИНН и справочнику](../reports/user-contractor-20261207/probe-identity.log).

Первый запуск в песочнице завершился ERROR setup из-за `DevToolsActivePort`. Повтор штатного сценария вне песочницы с `HEADLESS=false` и `USE_SELENOID=false` завершился тем же таймаутом на выборе подрядчика. ChromeDriver и автоматизированный Chrome завершились. [JUnit ошибки запуска](../reports/user-contractor-20261207/before-run.xml), [JUnit штатного прогона](../reports/user-contractor-20261207/full.xml), [новые JSON и скриншот](../reports/user-contractor-20261207/after/).

```powershell
.\.venv\Scripts\python.exe -m pytest 'tests/test_user_operations_lke.py::test_user_contractor_lke[lke]' --domain=com -q --tb=line -o addopts= --reruns 0 --show-capture=no --junitxml=reports/user-contractor-20261207/full.xml
```

Финальный JUnit группы: **0 PASS, 1 FAIL, 0 ERROR, 0 NOT RUN**. Статус ремонта этого же nodeid — **BLOCKED**. Диагностические проверки в счётчик baseline не входят. Прирост **0**, актуально **121 из 178**. PageObject и тест без изменений, назначение не выполнено. Обновлены PLAN, PROGRESS и KNOWN_ISSUES. После подтверждения доступности опорного подрядчика повторить полный цикл. Следующая доступная групповая диагностика в заданных границах — FILTER-USERS-RESULT.

## TARIFF-FTL-CC — 07.12.2026

STAGE (com), группа baseline `G423fd96374a5`. В [JUnit от 06.12](../reports/full-regress-20261206.xml) оба сценария остановились на втором клике. В [сохранённых JSON и скриншотах](../reports/ftl-cc-copy-20261207/before/) форма копирования открыта, XPath кнопки подтверждения даёт 0 совпадений. При свежей диагностике после «Сохранить» появился диалог ошибки с единственной кнопкой OK. Старый общий локатор принимал её за первое подтверждение, закрывал ошибку и ждал вторую кнопку. Диалог успеха с вопросом об удалении исходника при HTTP 400 отсутствует.

В `helpers/tariff_setup.py` добавлен общий сценарий для двух ролей. Он создаёт собственный уникальный исходник с тем же маршрутом, что в регрессе, и находит его по точному имени. В `pages/tariff_ftl_add_page.py` редакторы привязаны к трём ячейкам строки нужного ТС. По образцу копирования ЛУО успешная ветка проверяет заголовок, нажимает «Нет» в вопросе об удалении, сверяет отдельные ссылки исходника и копии, повторно открывает копию и проверяет три значения. При ошибке тест выводит текст диалога. В `tests/test_tariff_edit_lkp.py` и `tests/test_tariff_edit_lkz.py` изменены сценарии «Город — Город» и импорты общего сценария.

| Точный nodeid | JUnit / статус ремонта | Результат |
|---|---|---|
| `tests/test_tariff_edit_lkp.py::test_tariff_ftl_cc_copy_lkp[lkp]` | [FAIL](../reports/ftl-cc-copy-20261207/lkp-final-repeat.xml) / BLOCKED | Создание исходника №26782 вернуло HTTP 200. Сохранение копии вернуло HTTP 400 с текстом «Не удалось определить населенный пункт Воронеж». Тот же отказ ранее получен для №26780. |
| `tests/test_tariff_edit_lkz.py::test_tariff_ftl_cc_copy_lkz[lkz]` | [FAIL](../reports/ftl-cc-copy-20261207/lkz-final.xml) / BLOCKED | Создание исходника №26781 вернуло HTTP 200. Сохранение копии вернуло HTTP 400 с текстом «Не удалось определить населенный пункт Мурманск». |

В обеих ролях сетка показала изменение 6100 ₽ → 7600 ₽, 1300 ₽ → 1800 ₽ и 20 → 35 мин. `POST /v1/api/tariffs/create/fixed` отправил новые цены в `serviceCosts`, 760000 и 180000 копеек. Для времени простоя подтверждено значение в сетке. Сервер отклонил запросы без выдачи ID копии, до проверки повторно открытой карточки сценарии не дошли. Кнопки удаления исходников не нажимались. [Первый ответ ЛКП](../reports/ftl-cc-copy-20261207/lkp-query.log), [итоговый ответ ЛКП](../reports/ftl-cc-copy-20261207/lkp-final-repeat.log), [ответ ЛКЗ](../reports/ftl-cc-copy-20261207/lkz-final.log).

Первый диагностический запуск ЛКП остановился на поиске исходника из регресса в актуальной выдаче. Первый запуск с созданием собственного исходника остановился на подсказке для «Воронеж». С запросом «г Воронеж» создание и копирование дошли до сервера. В первом итоговом запуске ЛКП подсказка для того же запроса снова отсутствовала. [Поиск в списке](../reports/ftl-cc-copy-20261207/lkp-observe.xml), [первый запрос геокодера](../reports/ftl-cc-copy-20261207/lkp-first.xml), [итоговый запрос геокодера](../reports/ftl-cc-copy-20261207/lkp-final.xml).

Последовательные команды в обычном локальном Chrome с диагностикой HTTP и завершения процессов.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
$env:PYTHONIOENCODING = 'utf-8'
$env:PYTHONUNBUFFERED = '1'
$d = 'reports/ftl-cc-copy-20261207'
$env:PYTHONPATH = (Resolve-Path $d).Path
.\.venv\Scripts\python.exe -m pytest -p ftl_cc_observe 'tests/test_tariff_edit_lkz.py::test_tariff_ftl_cc_copy_lkz[lkz]' --domain=com -q -s --tb=short --show-capture=no -o addopts= --reruns 0 --junitxml="$d/lkz-final.xml"
.\.venv\Scripts\python.exe -m pytest -p ftl_cc_observe 'tests/test_tariff_edit_lkp.py::test_tariff_ftl_cc_copy_lkp[lkp]' --domain=com -q -s --tb=short --show-capture=no -o addopts= --reruns 0 --junitxml="$d/lkp-final-repeat.xml"
.\.venv\Scripts\python.exe -m pytest -p ftl_cc_observe 'tests/test_tariff_ftl_add_lkp.py::test_ftl_cc_tariff_add_lkp[lkp]' 'tests/test_tariff_ftl_add_lkz.py::test_ftl_cc_tariff_add_lkz[lkz]' --domain=com -q -s --tb=short --show-capture=no -o addopts= --reruns 0 --junitxml="$d/controls.xml"
```

Оба ранее зелёных контроля из `G7c9985c4f7a9`, `tests/test_tariff_ftl_add_lkp.py::test_ftl_cc_tariff_add_lkp[lkp]` и `tests/test_tariff_ftl_add_lkz.py::test_ftl_cc_tariff_add_lkz[lkz]`, дважды завершились FAIL при выборе города отправления до сохранения тарифа. Для повтора использована та же команда с `--junitxml="$d/controls-repeat.xml"`. В ЛКП журнал выводит `select_city_three` из поля `name` локатора `select_city_four` для Воронежа. В ЛКЗ не дождались `select_city_one` для Мурманска. Контрольные сценарии не менялись. [Первый JUnit](../reports/ftl-cc-copy-20261207/controls.xml), [повтор](../reports/ftl-cc-copy-20261207/controls-repeat.xml). Журналы подтвердили завершение собственных Chrome и ChromeDriver.

Итог по целевым сценариям **0 PASS, 2 FAIL в JUnit, 0 ERROR, 0 NOT RUN**. Статус ремонта обоих nodeid **BLOCKED**. Уникальный прирост 0. Из-за двух повторных FAIL контроля актуально **121 из 178** исходных nodeid. После исправления определения городов повторить оба сценария полностью. Следующая доступная группа по плану — USER-CONTRACTOR.

## TARIFF-LUO-SOURCE и TARIFF-LUO-INTEGER — 07.12.2026

STAGE (com), исходная группа `G76e0bdac7040`. Сверены [JUnit от 06.12](../reports/full-regress-20261206.xml) и [сохранённые JSON и скриншоты](../reports/luo-copy-20261207/before/). В ЛКП и ЛКЗ исходный код нажимал «Да» перед проверкой успеха, а скриншоты показывали сообщение об удалении исходников №26737 и №26738. В ЛКЭ тест ждал «Да» при диалоге с тремя ошибками целочисленной валидации. Фактическое состояние исторических №26737 и №26738 по данным стенда отдельно не проверялось.

В `helpers/tariff_setup.py` три сценария используют существующие шаги создания собственного исходника с уникальным именем. В `pages/tariff_luo_add_page.py` «Нет» и проверка заголовка успеха привязаны к вопросу об удалении. Сценарий проверяет обе записи по точным именам и разным ссылкам, затем повторно открывает копию и проверяет минимальную, почасовую и загородную стоимость. Редакторы привязаны к ячейкам строки «Грузчик». В трёх `tests/test_tariff_edit_*.py` изменены только сценарии копирования ПРР и их импорты.

- **ЛКП и ЛКЗ.** Подтверждена последовательность «Сохранить» → HTTP 200 и новый ID → «Тариф был успешно создан / Хотите удалить исходный тариф?» → «Нет» → обе записи в списке. В ЛКП проверки с Tab и Enter после ввода показали, что сетка возвращается к исходной цене. В итоговых прогонах обеих ролей поле принимало ввод, но запрос содержал три старых цены. Повторно открытые копии показали те же цены. Минимальная стоимость в ЛКП 3600 вместо 3093, в ЛКЗ 2604 вместо 2627.
- **ЛКЭ.** У №26769 создание отправило целое число копеек для каждой стоимости. При копировании видимые 2506, 735 и 384 ₽ соответствовали `baseLoadersWorkCosts[0].cost=250600.2`, `specialityServiceCosts[0].costPerService=73500.12` и `loadersWorkDistanceCosts[0].cost=38399.5` в запросе. Это исходные цены без НДС 205410, 60246 и 31475 копеек после умножения на 1,22. Копирование №26778 повторило тот же результат с 371999.96, 58100.06 и 17399.64 копейки. В обоих случаях HTTP 400 вернул три ошибки целочисленной валидации до появления диалога удаления. [Первый запрос](../reports/luo-copy-20261207/lke-evidence.log), [итоговый запрос](../reports/luo-copy-20261207/lke-final.log).

| Точный nodeid | JUnit / статус ремонта | Результат |
|---|---|---|
| `tests/test_tariff_edit_lkp.py::test_tariff_luo_copy_lkp[lkp]` | [FAIL](../reports/luo-copy-20261207/lkp-final.xml) / BLOCKED | Исходник №26774 сохранён, копия №26775 создана со старыми ценами. |
| `tests/test_tariff_edit_lkz.py::test_tariff_luo_copy_lkz[lkz]` | [FAIL](../reports/luo-copy-20261207/lkz-final.xml) / BLOCKED | Исходник №26776 сохранён, копия №26777 создана со старыми ценами. |
| `tests/test_tariff_edit_lke.py::test_tariff_luo_copy_lke[lke]` | [FAIL](../reports/luo-copy-20261207/lke-final.xml) / BLOCKED | Исходник №26778 создан, сохранение копии отклонено. |

Другие записи, оставленные диагностикой на STAGE: ЛКП №26770 и копия №26771 со старыми ценами, №26772 и №26773 без копий, ЛКЭ №26769 без копии. Кнопка «Да» в диагностических прогонах не нажималась. Контроль создания ПРР ЛКП создал №26779 и завершился [PASS](../reports/luo-copy-20261207/control-lkp-final.xml).

Последовательные команды в обычном локальном Chrome. Диагностический плагин записывает релевантные данные запросов и диалогов, не меняя действия сценария.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
$env:PYTHONIOENCODING = 'utf-8'
$env:PYTHONUNBUFFERED = '1'
$d = 'reports/luo-copy-20261207'
$env:PYTHONPATH = (Resolve-Path $d).Path
.\.venv\Scripts\python.exe -m pytest -p luo_observe 'tests/test_tariff_edit_lkp.py::test_tariff_luo_copy_lkp[lkp]' --domain=com -q -s --tb=short --show-capture=no -o addopts= --reruns 0 --junitxml="$d/lkp-final.xml"
.\.venv\Scripts\python.exe -m pytest -p luo_observe 'tests/test_tariff_edit_lkz.py::test_tariff_luo_copy_lkz[lkz]' --domain=com -q -s --tb=short --show-capture=no -o addopts= --reruns 0 --junitxml="$d/lkz-final.xml"
.\.venv\Scripts\python.exe -m pytest -p luo_observe 'tests/test_tariff_edit_lke.py::test_tariff_luo_copy_lke[lke]' --domain=com -q -s --tb=short --show-capture=no -o addopts= --reruns 0 --junitxml="$d/lke-final.xml"
.\.venv\Scripts\python.exe -m pytest -p luo_observe 'tests/test_tariff_luo_add_lkp.py::test_luo_tariff_add_lkp[lkp]' --domain=com -q -s --tb=short --show-capture=no -o addopts= --reruns 0 --junitxml="$d/control-lkp-final.xml"
```

Первая попытка ЛКЭ в песочнице остановилась на кодировке вывода, вторая — из-за ошибки старта Chrome. Полные прогоны выполнены с локальным разрешением. Журналы итоговых запусков подтвердили завершение собственных Chrome и ChromeDriver. По целевым сценариям **0 PASS, 3 FAIL в JUnit, 0 ERROR, 0 NOT RUN**. Все три FAIL имеют статус ремонта **BLOCKED**. Уникальный прирост 0, всего **123 из 178** подтверждённых baseline. После исправления редактора и сериализации цен повторить полные сценарии. Следующая доступная группа по плану — TARIFF-FTL-CC.

## FILTER-CARGO-TYPE — 07.12.2026

STAGE (com). Исходные падения относятся к группам `Gc7961486d81a` (ЛКЭ) и `Gcfb755a19bbd` (ЛКЗ). Свежий прогон ЛКЭ воспроизвёл отсутствие `2448445440000` сразу после выбора «Мешок». В обеих ролях отдельный поиск по штрихкоду нашёл точную строку, а проверка по типу и адресу отправления «Ижевск» показала последовательность `type=pallet` сразу после клика, затем `type=bag` и появление той же строки. Существующее ГМ доступно в обеих ролях и соответствует типу «Мешок». Новые тестовые записи не потребовались. [JSON и скриншоты от 06.12](../reports/cargo-type-20261207/before/), [свежий FAIL ЛКЭ](../reports/cargo-type-20261207/lke-before-local.xml), [диагностика обеих ролей](../reports/cargo-type-20261207/probe.log).

В `pages/filters_gm_lkz_lke_page.py` метод `GmFilters.filter_type_gm` теперь ждёт точную видимую строку по штрихкоду для каждого из трёх типов и проверяет, что опорные ГМ других типов исключены. Оба вызова метода покрыты полными прогонами.

| Точный nodeid | Итог | JUnit |
|---|---|---|
| `tests/test_filter_lke.py::test_filter_gm_lke[lke]` | PASS, 56,37 с | [ЛКЭ](../reports/cargo-type-20261207/lke.xml) |
| `tests/test_filter_lkz.py::test_filter_gm_lkz[lkz]` | PASS, 55,32 с | [ЛКЗ](../reports/cargo-type-20261207/lkz.xml) |

Команды последовательных полных прогонов в локальном Chrome.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
.\.venv\Scripts\python.exe -m pytest 'tests/test_filter_lke.py::test_filter_gm_lke[lke]' --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/cargo-type-20261207/lke.xml
.\.venv\Scripts\python.exe -m pytest 'tests/test_filter_lkz.py::test_filter_gm_lkz[lkz]' --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/cargo-type-20261207/lkz.xml
```

Первый запуск ЛКЭ в песочнице завершился ошибкой setup `DevToolsActivePort file doesn't exist`. Диагностика и полные прогоны выполнены в локальном Chrome вне песочницы. [JUnit ошибки setup](../reports/cargo-type-20261207/lke-before.xml).

Итог по целевым nodeid — **2 PASS, 0 FAIL, 0 ERROR, 0 BLOCKED, 0 NOT RUN**, без пропусков и автоматических повторов. Прирост к предыдущему учёту — **+2 из baseline, 121 → 123 из 178**. ЛКЭ вернулся в подтверждённые PASS, ЛКЗ подтверждён впервые. Следующая группа — TARIFF-LUO-SOURCE.

## SUBDIVISION-ID — повторное восстановление 07.12.2026

STAGE (com). Повторные падения группы baseline `Gec5760bd7e66` подтверждены полным [JUnit от 06.12](../reports/full-regress-20261206.xml) и [сохранёнными JSON и скриншотами](../reports/subdivision-id-20261207-before/). В обеих ролях диалог сообщил, что системный идентификатор уже существует. Кнопка `OK` была видима и доступна. Конфликтовали фиксированные `005` в ЛКП и `007` в ЛКЗ.

В `tests/test_subdivision_lkp.py` и `tests/test_subdivision_lkz.py` фикстура модуля генерирует ID через уже использовавшийся при редактировании `uuid4().hex[:12]` и добавляет его к имени. После проверки сообщения об успехе создание подтверждает видимость строки с точным именем и ID. Назначение выбирает это подразделение по имени. Редактирование находит его по исходной паре, сохраняет новую уникальную пару и удаляет по ней. Сценарии назначения и редактирования запускаются после создания в том же прогоне роли. Диагностика фиксированных ID обновлена в `KNOWN_ISSUES.md`, очередь — в `PLAN.md`.

| Точный nodeid | Группа | Полный запуск роли |
|---|---|---|
| `tests/test_subdivision_lkp.py::test_create_subdivision_lkp[lkp]` | Gec5760bd7e66 | PASS |
| `tests/test_subdivision_lkp.py::test_accept_user_to_division_lkp[lkp]` | G0924a5622fba, контроль | PASS |
| `tests/test_subdivision_lkp.py::test_edit_subdivision_lkp[lkp]` | Gb26e3d0b7cce, контроль | PASS |
| `tests/test_subdivision_lkz.py::test_create_subdivision_lkz[lkz]` | Gec5760bd7e66 | PASS |
| `tests/test_subdivision_lkz.py::test_accept_user_to_division_lkz[lkz]` | G0924a5622fba, контроль | PASS |
| `tests/test_subdivision_lkz.py::test_edit_subdivision_lkz[lkz]` | Gb26e3d0b7cce, контроль | PASS |

Команды последовательных запусков в локальном Chrome с `HEADLESS=false`, Python 3.14.0 и pytest 8.4.2.

```powershell
$env:HEADLESS = 'false'
.\.venv\Scripts\python.exe -m pytest 'tests/test_subdivision_lkp.py::test_create_subdivision_lkp[lkp]' 'tests/test_subdivision_lkp.py::test_accept_user_to_division_lkp[lkp]' 'tests/test_subdivision_lkp.py::test_edit_subdivision_lkp[lkp]' --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/subdivision-id-20261207-lkp-local.xml
.\.venv\Scripts\python.exe -m pytest 'tests/test_subdivision_lkz.py::test_create_subdivision_lkz[lkz]' 'tests/test_subdivision_lkz.py::test_accept_user_to_division_lkz[lkz]' 'tests/test_subdivision_lkz.py::test_edit_subdivision_lkz[lkz]' --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/subdivision-id-20261207-lkz-local.xml
```

В первом запуске ЛКП в песочнице Chrome завершился при создании сессии (`DevToolsActivePort file doesn't exist`). Все три сценария получили ERROR на setup до действий на STAGE. После запуска Chrome вне песочницы оба ролевых прогона завершились от setup до teardown. [JUnit ошибки setup](../reports/subdivision-id-20261207-lkp.xml), [JUnit ЛКП](../reports/subdivision-id-20261207-lkp-local.xml), [JUnit ЛКЗ](../reports/subdivision-id-20261207-lkz-local.xml).

Для проверки повторного запуска те же шесть точных nodeid переданы в один последовательный вызов pytest с теми же параметрами и `--junitxml=reports/subdivision-id-20261207-repeat.xml`. Все шесть снова PASS за 99,05 с, без FAIL, ERROR, SKIP и автоматических повторов. [JUnit повторного прогона](../reports/subdivision-id-20261207-repeat.xml).

Итог по уникальным nodeid группы и контролей — **6 PASS, 0 FAIL, 0 ERROR, 0 BLOCKED, 0 NOT RUN**. К срезу полного регресса возвращены два ранее учтённых baseline PASS (**119 → 121 из 178**). Впервые восстановленных baseline nodeid — **0**. Контроли уже проходили 06.12. Следующая группа — FILTER-CARGO-TYPE.

## FULL-REGRESS-20261206 — сверка с baseline

STAGE (com), 06.12.2026. **355 тестов, 289 PASS, 66 FAIL, 0 ERROR, 0 SKIP.** Все 178 точных nodeid присутствуют в JUnit. Их состав совпадает в сохранённых исходных JSON и в `repair/batches`. [JUnit полного регресса](../reports/full-regress-20261206.xml).

Указанный файл `reports/full-regress-20261206/failures_summary.md` в рабочей копии отсутствует. Сверка выполнена по JUnit, 65 совпавшим с ним JSON из `failures/` и выбранным скриншотам от 06.12.2026. Для падения админки использован traceback JUnit.

| Статус | Из baseline | Вне baseline | Всего |
|---|---:|---:|---:|
| PASS | 119 | 170 | 289 |
| FAIL · рабочая очередь | 26 | 2 | 28 |
| FAIL · заключительный этап | 10 | 0 | 10 |
| FAIL · FIXED_PENDING_BACKEND | 9 | 0 | 9 |
| FAIL · LEGACY_OUT_OF_SCOPE | 14 | 5 | 19 |
| **Всего** | **178** | **177** | **355** |

**119 из 178 восстановлены по свежему полному прогону.** Набор PASS от 04.12 сопоставлен с историческими результатами ремонта. Из 123 ранее учтённых сохранились 119, четыре повторно упали. Новых baseline PASS нет. Пять исторических OBSOLETE находятся вне baseline и в свежие FAIL не входят.

### Повторные падения после исторического PASS

| Точный nodeid | Предыдущий PASS | Статус после сверки |
|---|---|---|
| `tests/test_filter_lke.py::test_filter_gm_lke[lke]` | [JUnit](../reports/stage-recheck-20261204-chrome/run.xml) | Повторный FAIL, исключён из восстановленных |
| `tests/test_subdivision_lkp.py::test_create_subdivision_lkp[lkp]` | [JUnit](../reports/company-20261202-create-assign.xml) | Повторный FAIL, исключён из восстановленных |
| `tests/test_subdivision_lkz.py::test_create_subdivision_lkz[lkz]` | [JUnit](../reports/company-20261202-create-assign.xml) | Повторный FAIL, исключён из восстановленных |
| `tests/test_user_operations_lke.py::test_user_contractor_lke[lke]` | [JUnit](../reports/stage-recheck-20261204-chrome/run.xml) | Повторный FAIL, исключён из восстановленных |
| `tests/test_registration_new.py::test_simple_registration_new_lke_with_email[without_login]` | [JUnit](../reports/registration-20261203-kpp.xml) | Повторный FAIL, уже был FIXED_PENDING_BACKEND к 04.12 |

### Новые падения вне baseline — 7

- `tests/test_uploading_documents.py::test_export_cdr_lkz[lkz]` — CDR-EXPORT.
- `tests/test_admin.py::TestAdminPanel::test_filters_in_employees` — ADMIN-EMPLOYEE-FILTER.
- `tests/test_history_lke.py::test_journal_order_lke[lke]` — OLD-PRODUCER.
- `tests/test_history_lkz.py::test_journal_order_lkz[lkz]` — OLD-PRODUCER.
- `tests/test_order_ftl.py::test_ftl_request_add_lkz[lkz]` — OLD-PRODUCER.
- `tests/test_order_ftl.py::test_ftl_request_add_lke[lke]` — OLD-PRODUCER.
- `tests/test_filter_old_ftl.py::test_filter_delayed_order_lkz[lkz]` — OLD-MENU.

Пять из семи относятся к OLD. В рабочую очередь входят фильтр сотрудников админки и экспорт заявок ЛКЗ.

### Все 66 FAIL по свежим группам

Описание причин и очередь приведены в [PLAN.md](PLAN.md). Каждая строка ниже соответствует одному фактическому FAIL. LEGACY_OUT_OF_SCOPE и FIXED_PENDING_BACKEND определяют дальнейшую работу с этим FAIL.

#### Рабочая очередь

| Группа | Точный nodeid | Baseline | Диагностика |
|---|---|---|---|
| SUBDIVISION-ID | `tests/test_subdivision_lkp.py::test_create_subdivision_lkp[lkp]` | Gec5760bd7e66 | [JSON](../failures/tests_test_subdivision_lkp.py_test_create_subdivision_lkp%5Blkp%5D.json) |
| SUBDIVISION-ID | `tests/test_subdivision_lkz.py::test_create_subdivision_lkz[lkz]` | Gec5760bd7e66 | [JSON](../failures/tests_test_subdivision_lkz.py_test_create_subdivision_lkz%5Blkz%5D.json) |
| FILTER-CARGO-TYPE | `tests/test_filter_lke.py::test_filter_gm_lke[lke]` | Gc7961486d81a | [JSON](../failures/tests_test_filter_lke.py_test_filter_gm_lke%5Blke%5D.json) |
| FILTER-CARGO-TYPE | `tests/test_filter_lkz.py::test_filter_gm_lkz[lkz]` | Gcfb755a19bbd | [JSON](../failures/tests_test_filter_lkz.py_test_filter_gm_lkz%5Blkz%5D.json) |
| TARIFF-LUO-SOURCE | `tests/test_tariff_edit_lkp.py::test_tariff_luo_copy_lkp[lkp]` | G76e0bdac7040 | [JSON](../failures/tests_test_tariff_edit_lkp.py_test_tariff_luo_copy_lkp%5Blkp%5D.json) · [скриншот](../screens/tests_test_tariff_edit_lkp.py_test_tariff_luo_copy_lkp%5Blkp%5D_2026.12.06.12.19.55.png) |
| TARIFF-LUO-SOURCE | `tests/test_tariff_edit_lkz.py::test_tariff_luo_copy_lkz[lkz]` | G76e0bdac7040 | [JSON](../failures/tests_test_tariff_edit_lkz.py_test_tariff_luo_copy_lkz%5Blkz%5D.json) · [скриншот](../screens/tests_test_tariff_edit_lkz.py_test_tariff_luo_copy_lkz%5Blkz%5D_2026.12.06.12.22.06.png) |
| TARIFF-LUO-INTEGER | `tests/test_tariff_edit_lke.py::test_tariff_luo_copy_lke[lke]` | G76e0bdac7040 | [JSON](../failures/tests_test_tariff_edit_lke.py_test_tariff_luo_copy_lke%5Blke%5D.json) · [скриншот](../screens/tests_test_tariff_edit_lke.py_test_tariff_luo_copy_lke%5Blke%5D_2026.12.06.12.17.22.png) |
| TARIFF-FTL-CC | `tests/test_tariff_edit_lkp.py::test_tariff_ftl_cc_copy_lkp[lkp]` | G423fd96374a5 | [JSON](../failures/tests_test_tariff_edit_lkp.py_test_tariff_ftl_cc_copy_lkp%5Blkp%5D.json) · [скриншот](../screens/tests_test_tariff_edit_lkp.py_test_tariff_ftl_cc_copy_lkp%5Blkp%5D_2026.12.06.12.20.38.png) |
| TARIFF-FTL-CC | `tests/test_tariff_edit_lkz.py::test_tariff_ftl_cc_copy_lkz[lkz]` | G423fd96374a5 | [JSON](../failures/tests_test_tariff_edit_lkz.py_test_tariff_ftl_cc_copy_lkz%5Blkz%5D.json) · [скриншот](../screens/tests_test_tariff_edit_lkz.py_test_tariff_ftl_cc_copy_lkz%5Blkz%5D_2026.12.06.12.22.50.png) |
| USER-CONTRACTOR | `tests/test_user_operations_lke.py::test_user_contractor_lke[lke]` | G7c2d010c495e | [JSON от 06.12](../reports/user-contractor-20261207/before/tests_test_user_operations_lke.py_test_user_contractor_lke%5Blke%5D.json) |
| TARIFF-FTL-ML | `tests/test_tariff_edit_lke.py::test_ftl_ml_tariff_copy_lke[lke]` | G236056ba3c54 | [JSON](../failures/tests_test_tariff_edit_lke.py_test_ftl_ml_tariff_copy_lke%5Blke%5D.json) · [скриншот](../screens/tests_test_tariff_edit_lke.py_test_ftl_ml_tariff_copy_lke%5Blke%5D_2026.12.06.12.18.42.png) |
| TARIFF-LTL-NAV | `tests/test_tariff_ltl_add_lkz.py::test_ltl_tariff_add_lkz[lkz]` | Ga2aa2c5e08d0 | [JSON](../failures/tests_test_tariff_ltl_add_lkz.py_test_ltl_tariff_add_lkz%5Blkz%5D.json) · [скриншот](../screens/tests_test_tariff_ltl_add_lkz.py_test_ltl_tariff_add_lkz%5Blkz%5D_2026.12.06.12.28.32.png) |
| CARGO-OWN-RESET | `tests/test_cargo_place_edit.py::test_cargo_place_edit_own_lke[lke]` | G94ffe54d2f92 | [JSON](../reports/cargo-edit-20261208/before/tests_test_cargo_place_edit.py_test_cargo_place_edit_own_lke%5Blke%5D.json) |
| CARGO-INNER-TNVED | `tests/test_cargo_place_edit.py::test_cargo_place_edit_inner_lke[lke]` | G4656eb694bdb | [JSON](../reports/cargo-edit-20261208/before/tests_test_cargo_place_edit.py_test_cargo_place_edit_inner_lke%5Blke%5D.json) |
| FILTER-USERS-SUBDIVISION | `tests/test_filter_lke.py::test_filter_users_lke[lke]` | G57b0897eb5ad | [JSON](../failures/tests_test_filter_lke.py_test_filter_users_lke%5Blke%5D.json) |
| FILTER-USERS-RESULT | `tests/test_filter_lkp.py::test_filter_users_lkp[lkp]` | G880409209f52 | [JSON](../reports/users-result-20261207/before/tests_test_filter_lkp.py_test_filter_users_lkp%5Blkp%5D.json) |
| FILTER-USERS-RESULT | `tests/test_filter_lkz.py::test_filter_users_lkz[lkz]` | G340c7ec83421 | [JSON](../reports/users-result-20261207/before/tests_test_filter_lkz.py_test_filter_users_lkz%5Blkz%5D.json) |
| FILTER-SHIPMENT-NEGATIVE | `tests/test_filter_lkz.py::test_filter_assignment2_lkz[lkz]` | Ge618c8d615f7 | [JSON](../failures/tests_test_filter_lkz.py_test_filter_assignment2_lkz%5Blkz%5D.json) |
| FILTER-RESPONSIBLE-NEGATIVE | `tests/test_filter_lkz.py::test_filter_user_responsible_lkz[lkz]` | Gd4f8361d70d8 | [JSON](../failures/tests_test_filter_lkz.py_test_filter_user_responsible_lkz%5Blkz%5D.json) |
| FILTER-REQUESTS-STATUS | `tests/test_filter_new_ftl.py::test_filters_new_ftl_lkz[lkz]` | G4f2f8c86c7bf | [JSON](../failures/tests_test_filter_new_ftl.py_test_filters_new_ftl_lkz%5Blkz%5D.json) |
| FILTER-REQUESTS-RESULT | `tests/test_filter_new_ftl.py::test_filters_new_ftl_lke[lke]` | G75f80aa56c5e | [JSON](../failures/tests_test_filter_new_ftl.py_test_filters_new_ftl_lke%5Blke%5D.json) |
| FILTER-REQUESTS-RESULT | `tests/test_filter_new_ftl.py::test_filters_new_ftl_lkp[lkp]` | G572348b6fb03 | [JSON](../failures/tests_test_filter_new_ftl.py_test_filters_new_ftl_lkp%5Blkp%5D.json) |
| INSURANCE-CONTRACT | `tests/test_insurance_operations.py::test_insurance_contract_attach_lkp[lkp]` | Gcc9b223d1c9d | [JSON](../failures/tests_test_insurance_operations.py_test_insurance_contract_attach_lkp%5Blkp%5D.json) |
| REGISTRY-HEADING | `tests/test_sidebar.py::test_sidebar_lke[lke]` | G27ee3d82f91b | [JSON](../failures/tests_test_sidebar.py_test_sidebar_lke%5Blke%5D.json) |
| TOPBAR-LKZ-OPTION | `tests/test_topbar.py::test_topbar_lkz[lkz]` | G212415764e83 | [JSON](../reports/topbar-20261208/before/tests_test_topbar.py_test_topbar_lkz%5Blkz%5D.json) |
| TOPBAR-LKE-NAV | `tests/test_topbar.py::test_topbar_lke[lke]` | Ge823f8bdf37c | [JSON](../reports/topbar-20261208/before/tests_test_topbar.py_test_topbar_lke%5Blke%5D.json) |
| CDR-EXPORT | `tests/test_uploading_documents.py::test_export_cdr_lkz[lkz]` | вне baseline | [JSON](../failures/tests_test_uploading_documents.py_test_export_cdr_lkz%5Blkz%5D.json) |
| ADMIN-EMPLOYEE-FILTER | `tests/test_admin.py::TestAdminPanel::test_filters_in_employees` | вне baseline | [JUnit полного регресса](../reports/full-regress-20261206.xml) |

#### Заключительный этап

| Группа | Точный nodeid | Baseline | Диагностика |
|---|---|---|---|
| CDR-FTL-ADDRESS | `tests/test_cdr_ftl.py::test_add_new_ftl_lkz_lkp[lkz]` | G859e4dc9a9c6 | [JSON](../failures/tests_test_cdr_ftl.py_test_add_new_ftl_lkz_lkp%5Blkz%5D.json) |
| CDR-FTL-ADDRESS | `tests/test_cdr_ftl.py::test_add_new_ftl_lkz_lke[lkz]` | G859e4dc9a9c6 | [JSON](../failures/tests_test_cdr_ftl.py_test_add_new_ftl_lkz_lke%5Blkz%5D.json) |
| CDR-FTL-ADDRESS | `tests/test_cdr_ftl.py::test_add_new_ftl_lkz_dop[lkz]` | G859e4dc9a9c6 | [JSON](../failures/tests_test_cdr_ftl.py_test_add_new_ftl_lkz_dop%5Blkz%5D.json) |
| CDR-FTL-ADDRESS | `tests/test_cdr_ftl.py::test_add_new_ftl_lkz_asr[lkz]` | G859e4dc9a9c6 | [JSON](../failures/tests_test_cdr_ftl.py_test_add_new_ftl_lkz_asr%5Blkz%5D.json) |
| CDR-LTL-CARGO | `tests/test_cdr_ftl.py::test_add_new_ltl_lkz[lkz]` | Ga47a903232f1 | [JSON](../failures/tests_test_cdr_ftl.py_test_add_new_ltl_lkz%5Blkz%5D.json) |
| CDR-OPEN-REQUEST | `tests/test_cdr_ftl.py::test_lkp_confirm_delivery[lkp]` | Gb3efca1be6f8 | [JSON](../failures/tests_test_cdr_ftl.py_test_lkp_confirm_delivery%5Blkp%5D.json) |
| CDR-OPEN-REQUEST | `tests/test_cdr_ftl.py::test_republishing_new_ftl_lke_lkp[lke]` | Gb3efca1be6f8 | [JSON](../failures/tests_test_cdr_ftl.py_test_republishing_new_ftl_lke_lkp%5Blke%5D.json) |
| CDR-OPEN-REQUEST | `tests/test_cdr_ftl.py::test_confirm_new_ftl_lke_lkp[lkp]` | Gb3efca1be6f8 | [JSON](../failures/tests_test_cdr_ftl.py_test_confirm_new_ftl_lke_lkp%5Blkp%5D.json) |
| REQUEST-FTL-BARCODE | `tests/test_request_ftl_add.py::test_ftl_request_no_publish_add_lkz[lkz]` | G4656eb694bdb | [JSON](../failures/tests_test_request_ftl_add.py_test_ftl_request_no_publish_add_lkz%5Blkz%5D.json) |
| REQUEST-FTL-BARCODE | `tests/test_request_ftl_add.py::test_ftl_request_republish_lke[lke]` | G4656eb694bdb | [JSON](../failures/tests_test_request_ftl_add.py_test_ftl_request_republish_lke%5Blke%5D.json) |

#### FIXED_PENDING_BACKEND

| Группа | Точный nodeid | Baseline | Диагностика |
|---|---|---|---|
| REGISTRATION-MAILBOX | `tests/test_registration_new.py::test_registration_new_lkz_with_email1[via_link]` | G960537299375 | [JSON](../failures/tests_test_registration_new.py_test_registration_new_lkz_with_email1%5Bvia_link%5D.json) |
| REGISTRATION-MAILBOX | `tests/test_registration_new.py::test_registration_new_lkp_by_expeditor_link[via_link]` | G331b31e3de6c | [JSON](../failures/tests_test_registration_new.py_test_registration_new_lkp_by_expeditor_link%5Bvia_link%5D.json) |
| REGISTRATION-MAILBOX | `tests/test_registration_new.py::test_registration_new_lkp_by_lkz_link[via_link]` | G960537299375 | [JSON](../failures/tests_test_registration_new.py_test_registration_new_lkp_by_lkz_link%5Bvia_link%5D.json) |
| REGISTRATION-MAILBOX | `tests/test_registration_new.py::test_simple_registration_new_lkz_with_email[without_login]` | G960537299375 | [JSON](../failures/tests_test_registration_new.py_test_simple_registration_new_lkz_with_email%5Bwithout_login%5D.json) |
| REGISTRATION-MAILBOX | `tests/test_registration_new.py::test_simple_registration_new_lke_with_email[without_login]` | G960537299375 | [JSON](../failures/tests_test_registration_new.py_test_simple_registration_new_lke_with_email%5Bwithout_login%5D.json) |
| REGISTRATION-MAILBOX | `tests/test_registration_new.py::test_simple_registration_new_lkp_with_email[without_login]` | G93dd344b5d19 | [JSON](../failures/tests_test_registration_new.py_test_simple_registration_new_lkp_with_email%5Bwithout_login%5D.json) |
| REGISTRATION-MAILBOX | `tests/test_registration_new.py::test_reset_password_lkz[without_login]` | G960537299375 | [JSON](../failures/tests_test_registration_new.py_test_reset_password_lkz%5Bwithout_login%5D.json) |
| REGISTRATION-MAILBOX | `tests/test_registration_new.py::test_reset_password_lke[without_login]` | G960537299375 | [JSON](../failures/tests_test_registration_new.py_test_reset_password_lke%5Bwithout_login%5D.json) |
| REGISTRATION-MAILBOX | `tests/test_registration_new.py::test_reset_password_lkp[without_login]` | G50cbfbdf6f6d | [JSON](../failures/tests_test_registration_new.py_test_reset_password_lkp%5Bwithout_login%5D.json) |

#### LEGACY_OUT_OF_SCOPE

| Группа | Точный nodeid | Baseline | Диагностика |
|---|---|---|---|
| OLD-PRODUCER | `tests/test_history_lke.py::test_journal_order_lke[lke]` | вне baseline | [JSON](../failures/tests_test_history_lke.py_test_journal_order_lke%5Blke%5D.json) |
| OLD-PRODUCER | `tests/test_history_lkz.py::test_journal_order_lkz[lkz]` | вне baseline | [JSON](../failures/tests_test_history_lkz.py_test_journal_order_lkz%5Blkz%5D.json) |
| OLD-PRODUCER | `tests/test_order_ftl.py::test_ftl_request_add_lkz[lkz]` | вне baseline | [JSON](../failures/tests_test_order_ftl.py_test_ftl_request_add_lkz%5Blkz%5D.json) |
| OLD-PRODUCER | `tests/test_order_ftl.py::test_ftl_request_add_lke[lke]` | вне baseline | [JSON](../failures/tests_test_order_ftl.py_test_ftl_request_add_lke%5Blke%5D.json) |
| OLD-PRODUCER | `tests/test_order_ftl.py::test_ftl_order_republish2_lke[lke]` | G3783278bfbca | [JSON](../failures/tests_test_order_ftl.py_test_ftl_order_republish2_lke%5Blke%5D.json) |
| OLD-RATE | `tests/test_order_ftl.py::test_ftl_order_republish1_lke[lke]` | Gbea2e8cbe385 | [JSON](../failures/tests_test_order_ftl.py_test_ftl_order_republish1_lke%5Blke%5D.json) |
| OLD-RATE | `tests/test_order_ftl.py::test_ftl_order_lkz[lkz]` | G68aab70fd36c | [JSON](../failures/tests_test_order_ftl.py_test_ftl_order_lkz%5Blkz%5D.json) |
| OLD-RATE | `tests/test_order_ftl.py::test_ftl_order_lke[lke]` | G782a45b7df14 | [JSON](../failures/tests_test_order_ftl.py_test_ftl_order_lke%5Blke%5D.json) |
| OLD-API-CUSTOM-PROPERTIES | `tests/test_filter_old_ftl.py::test_filter_old_ftl_lkz[lkz]` | Gb171c58bb761 | [JSON](../failures/tests_test_filter_old_ftl.py_test_filter_old_ftl_lkz%5Blkz%5D.json) |
| OLD-API-CUSTOM-PROPERTIES | `tests/test_filter_old_ftl.py::test_filter_old_ftl_lke[lke]` | Gd650c692e7bc | [JSON](../failures/tests_test_filter_old_ftl.py_test_filter_old_ftl_lke%5Blke%5D.json) |
| OLD-MENU | `tests/test_filter_old_ftl.py::test_filter_old_ftl_lkp[lkp]` | G2b085664d63d | [JSON](../failures/tests_test_filter_old_ftl.py_test_filter_old_ftl_lkp%5Blkp%5D.json) |
| OLD-MENU | `tests/test_filter_old_ftl.py::test_filter_delayed_order_lkz[lkz]` | вне baseline | [JSON](../failures/tests_test_filter_old_ftl.py_test_filter_delayed_order_lkz%5Blkz%5D.json) |
| OLD-MENU | `tests/test_filter_old_ftl.py::test_filter_insured_order_lke[lke]` | G8dc9a3cb8371 | [JSON](../failures/tests_test_filter_old_ftl.py_test_filter_insured_order_lke%5Blke%5D.json) |
| OLD-FILTER-RECORD | `tests/test_filter_old_ftl.py::test_filter_order_ftl_lkp[lkp]` | G7fe8ce4f8be9 | [JSON](../failures/tests_test_filter_old_ftl.py_test_filter_order_ftl_lkp%5Blkp%5D.json) |
| OLD-FILTER-RECORD | `tests/test_filter_old_ftl.py::test_filter_insured_order_lkz[lkz]` | G0d730f89c43b | [JSON](../failures/tests_test_filter_old_ftl.py_test_filter_insured_order_lkz%5Blkz%5D.json) |
| OLD-FILTER-RECORD | `tests/test_filter_old_ftl.py::test_filter_insured_order_lkp[lkp]` | Gb25846ecf39c | [JSON](../failures/tests_test_filter_old_ftl.py_test_filter_insured_order_lkp%5Blkp%5D.json) |
| OLD-REGISTRY-MENU | `tests/test_sorting.py::test_sorting_orders_lke[lke]` | Ga375c3f270d6 | [JSON](../failures/tests_test_sorting.py_test_sorting_orders_lke%5Blke%5D.json) |
| OLD-REGISTRY-MENU | `tests/test_sorting.py::test_sorting_orders_lkp[lkp]` | G991ca1d8e52b | [JSON](../failures/tests_test_sorting.py_test_sorting_orders_lkp%5Blkp%5D.json) |
| OLD-SCENARIO-INTERCEPT | `tests/test_scenarios.py::test_scenario_one_lkz[lkz]` | G7b0c6276fc61 | [JSON](../failures/tests_test_scenarios.py_test_scenario_one_lkz%5Blkz%5D.json) |

Изменены `repair/PLAN.md`, `repair/PROGRESS.md` и `repair/KNOWN_ISSUES.md`. В этой сессии pytest не запускался. Следующая группа — SUBDIVISION-ID.

## История ремонта до 06.12.2026

Исходная оценка: 180 из 350. В baseline `20261201-131550` сохранено 178 JSON-отчётов о падениях и 188 скриншотов. Подтверждено исправлений в этой сессии: 14 уникальных nodeid.

## G7c9985c4f7a9 — создание FTL-тарифов, 2026-12-01

Во всех 10 отчётах прежний XPath сначала находил скрытую кнопку «Перейти к регистрации», затем видимую и доступную `OK`. В `pages/tariff_ftl_add_page.py` локатор `FTLTariffAdd.confirm_button` уточнён по точным надписям `OK` и «Да». На сохранённых фрагментах для каждого nodeid найдено одно совпадение.

| nodeid | Статус в обычном Chrome |
|---|---|
| `tests/test_tariff_ftl_add_lke.py::test_ftl_cc_tariff_add_lke[lke]` | PASS |
| `tests/test_tariff_ftl_add_lke.py::test_ftl_hh_tariff_add_lke[lke]` | PASS |
| `tests/test_tariff_ftl_add_lke.py::test_ftl_ml_tariff_add_lke[lke]` | PASS |
| `tests/test_tariff_ftl_add_lkp.py::test_ftl_cc_tariff_add_lkp[lkp]` | PASS |
| `tests/test_tariff_ftl_add_lkp.py::test_ftl_h_tariff_add_lkp[lkp]` | PASS |
| `tests/test_tariff_ftl_add_lkp.py::test_ftl_ml_tariff_add_lkp[lkp]` | PASS |
| `tests/test_tariff_ftl_add_lkz.py::test_ftl_cc_tariff_add_lkz[lkz]` | PASS |
| `tests/test_tariff_ftl_add_lkz.py::test_ftl_h_tariff_add_lkz[lkz]` | PASS |
| `tests/test_tariff_ftl_add_lkz.py::test_ftl_ml_tariff_add_lkz[lkz]` | PASS |
| `tests/test_tariff_ftl_add_lkz.py::test_ftl_pp_tariff_add_lkz[lkz]` | PASS |

Представитель прошёл в запуске с `HEADLESS=false`:

```powershell
.\.venv\Scripts\python.exe -m pytest 'tests/test_tariff_ftl_add_lke.py::test_ftl_cc_tariff_add_lke[lke]' 'tests/test_tariff_edit_lke.py::test_tariff_ftl_cc_copy_lke[lke]' --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/ftl-confirm-20261201-headed.xml
```

Остальные девять тестов прошли в серийном запуске. Итог группы: **10 PASS**.

## G423fd96374a5 — копирование FTL-тарифов, 2026-12-01

Во всех восьми отчётах прежний XPath находил ту же скрытую кнопку регистрации перед видимой и доступной «Да». Изменение в `pages/tariff_ftl_add_page.py` оставило одно совпадение в каждом фрагменте baseline.

| nodeid | Статус в обычном Chrome |
|---|---|
| `tests/test_tariff_edit_lke.py::test_tariff_ftl_cc_copy_lke[lke]` | PASS |
| `tests/test_tariff_edit_lke.py::test_tariff_ftl_h_copy_lke[lke]` | PASS |
| `tests/test_tariff_edit_lkp.py::test_ftl_ml_tariff_copy_lkp[lkp]` | FAIL |
| `tests/test_tariff_edit_lkp.py::test_tariff_ftl_cc_copy_lkp[lkp]` | FAIL |
| `tests/test_tariff_edit_lkp.py::test_tariff_ftl_h_copy_lkp[lkp]` | PASS |
| `tests/test_tariff_edit_lkz.py::test_ftl_ml_tariff_copy_lkz[lkz]` | FAIL |
| `tests/test_tariff_edit_lkz.py::test_tariff_ftl_cc_copy_lkz[lkz]` | FAIL |
| `tests/test_tariff_edit_lkz.py::test_tariff_ftl_h_copy_lkz[lkz]` | PASS |

Итог группы: **4 PASS, 4 FAIL**. Во всех четырёх свежих дайджестах после таймаута видна форма копирования с кнопкой «Сохранить». Для `test_ftl_ml_tariff_copy_lkz[lkz]` диагностический повтор подтвердил успешный первый клик по `confirm_button` и таймаут на втором, закрывающем результат. Повтор `test_tariff_ftl_cc_copy_lkp[lkp]` остановился раньше, при переходе к списку тарифов. Отчёт повтора — `reports/ftl-confirm-20261201-diagnostic.xml`.

## Серийный запуск и связанные сценарии

Представители обеих групп прошли в запуске выше. Остальные nodeid выполнялись последовательно, с `HEADLESS=false`:

```powershell
$groups = 'G7c9985c4f7a9','G423fd96374a5'
$nodes = @($groups | ForEach-Object { (Get-Content -Raw "repair/batches/$_.json" | ConvertFrom-Json).nodeid | Select-Object -Skip 1 })
$controls = @(
    'tests/test_tariff_edit_lke.py::test_tariff_ltl_copy_lke[lke]'
    'tests/test_tariff_edit_lkp.py::test_tariff_luo_copy_lkp[lkp]'
    'tests/test_tariff_edit_lkp.py::test_tariff_ltl_copy_lkp[lkp]'
    'tests/test_tariff_edit_lkz.py::test_tariff_luo_copy_lkz[lkz]'
    'tests/test_tariff_edit_lkz.py::test_tariff_ltl_copy_lkz[lkz]'
)
.\.venv\Scripts\python.exe -m pytest @nodes @controls --domain=com -q --tb=no -o addopts= --reruns 0 --junitxml=reports/ftl-confirm-20261201-batch.xml
```

Серийный запуск: 12 PASS, 9 FAIL, 0 ошибок setup/teardown, 0 пропусков. Среди пяти связанных сценариев с историческим PASS в Allure все пять завершились FAIL. Первые четыре nodeid из `$controls` завершились таймаутом `confirm_button`, последний — таймаутом `tariffs_list_button`. Все 18 nodeid групп выполнены. Перед обычным Chrome оба представителя в headless-режиме завершились перехватом клика по полю формы ссылкой `vezubr.ru`.

Пять связанных сценариев были выбраны по общему маршруту копирования. Проверка вызовов показала, что они используют отдельные PageObject `LTLTariffAdd` и `LUOTariffAdd`. Их результаты не входят в итог двух групп. В диагностическом повторе LTL под `lke` остановился раньше на перекрытии ссылки, а ЛУО под `lkp` снова завершился таймаутом своего `confirm_button`. Отчёт — `reports/ftl-confirm-20261201-controls.xml`. Прямых ранее зелёных потребителей изменённого локатора за пределами групп для разрешённой проверки не найдено.

## G423fd96374a5 — повторная диагностика четырёх FAIL, 2026-12-01

| nodeid | Результат | Причина отсутствия окна результата |
|---|---|---|
| `tests/test_tariff_edit_lkp.py::test_tariff_ftl_cc_copy_lkp[lkp]` | FAIL / BLOCKED | После «Да» приложение сообщило «Не удалось определить населенный пункт Воронеж». |
| `tests/test_tariff_edit_lkz.py::test_tariff_ftl_cc_copy_lkz[lkz]` | FAIL / BLOCKED | После «Да» приложение сообщило «Не удалось определить населенный пункт Мурманск». |
| `tests/test_tariff_edit_lkp.py::test_ftl_ml_tariff_copy_lkp[lkp]` | FAIL / BLOCKED | HTTP 400 для трёх дробных значений `serviceCosts[].costPerService`. |
| `tests/test_tariff_edit_lkz.py::test_ftl_ml_tariff_copy_lkz[lkz]` | FAIL / BLOCKED | HTTP 400 для тех же трёх полей. |

Точные nodeid выше выполнены последовательно в обычном Chrome через `.venv\Scripts\python.exe`, `pytest.main([...])` с параметрами `--domain=com -q --tb=short -o addopts= --reruns 0`. Временные обёртки в процессе pytest фиксировали результаты шагов и типы значений HTTP без изменения файлов тестов. Исходы:

- `reports/ftl-copy-20261201-network.xml` — оба фиксированных тарифа дошли до «Да» и завершились FAIL. Два запуска «Пробега» остановились на перекрытии меню при входе.
- `reports/ftl-copy-20261201-mileage.xml` и `reports/ftl-copy-20261201-detail.xml` — оба сценария «Пробег» дошли до сохранения и завершились FAIL. Приложение показало «Значение не является допустимым целым числом». Повторная диагностика перехватила HTTP 400. В одном запуске для диагностики повторно штатно закрыли задержавшееся окно регистрации ЭПД.
- `reports/ftl-copy-20261201-validation.xml` и `reports/ftl-copy-20261201-validation-lkp.xml` — ответ указал `serviceCosts[0..2].costPerService`. Запрос содержал дробные стоимости услуг и целые параметры минимальной стоимости. В ЛКП после трёх вводов сетка перед сохранением по-прежнему показывала исходные стоимости.
- `reports/ftl-copy-20261201-enter-probe.xml` — Enter в ЛКЗ не закрепил новые стоимости, сохранение снова вернуло HTTP 400. `reports/ftl-copy-20261201-focused-lkp.xml` — полное выделение текста в активном поле и выход по Tab также не устранили HTTP 400. При этом позиционные локаторы открыли столбцы 2, 2 и 3, поэтому три ввода не покрыли три разные ячейки. Аналогичный запуск ЛКЗ остановился раньше при переходе к списку тарифов (`reports/ftl-copy-20261201-focused-probe.xml`).

Итог сессии по целевым nodeid — **0 PASS, 4 FAIL**. Код тестов и PageObject в этой сессии не менялся, контрольных прогонов изменённого кода нет. Следующие действия зафиксированы в `KNOWN_ISSUES.md`: проверить разрешение исходных городов при копировании и семантику выбора и подтверждения каждой услуги в редакторе «Пробега».

Ручная проверка пользователя в ЭП дополнила диагностику `FTL-COPY-SERVICE-COST`. Создание тарифа через `/v1/api/tariffs/create/mileage-point-downtime` прошло с целыми значениями `serviceCosts[].costPerService` (43200, 4300, 2200). При копировании в ЛКП и ЛКЗ тот же endpoint вернул HTTP 400 для дробных значений в этих полях. Ручная проверка подтверждает приём целых значений при создании. Для копирования ещё нужно установить, на каком шаге дробные стоимости попадают в запрос.

При ручном копировании пользователь изменил стоимость услуг, но сохранённая копия получила прежние значения `costPerService` по всем трём `article`. При этом тариф создался без ошибки, а параметры минимальной стоимости обновились: `mileage` (325 → 66), `workMinutes` (45 → 90), `pointsCount` (54 → 1). Потеря правок стоимости услуг воспроизводится вручную. В автотестах ЛКП и ЛКЗ дополнительно возникает HTTP 400 из-за дробных значений в запросе. Причинная связь между потерей правок и HTTP 400 пока не установлена.

## Проверка кода создания FTL-тарифа «Пробег»

В тестах создания ЛКЭ, ЛКП и ЛКЗ для каждой из трёх стоимостей есть один явный вызов `click_button` и один `input_in_field`. В этих вызовах `input_in_field` выполняет один `send_keys(value)` с настройками по умолчанию `click_first=False` и `press_enter=False`. Для уже открытых полей пробега, количества точек и времени простоя используются отдельные вызовы ввода без предварительного клика в каждое поле.

Две записи `Click on add_min_price_button` могут выглядеть как повтор. `add_min_price_button` открывает форму минимальной стоимости, а `add_confirm_button` подтверждает её. У них разные XPath, но в `pages/tariff_ftl_add_page.py` совпадает поле `name`, используемое в журнале. Проверка статическая. Позиционные XPath оставляют риск повторно выбрать ту же ячейку, хотя в коде по одному клику на каждый шаг.

## G423fd96374a5 — копирование «Пробега» без редактирования стоимостей

По согласованию закомментированы три пары клик + ввод в `tests/test_tariff_edit_lkp.py` и `tests/test_tariff_edit_lkz.py`. TODO ссылается на задачу для фронтенда `FTL-COPY-SERVICE-COST-MANUAL`. Сохранение и проверка окна результата выполняются штатно.

```powershell
.\.venv\Scripts\python.exe -m pytest 'tests/test_tariff_edit_lkp.py::test_ftl_ml_tariff_copy_lkp[lkp]' 'tests/test_tariff_edit_lkz.py::test_ftl_ml_tariff_copy_lkz[lkz]' --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/ftl-copy-20261201-without-service-edits.xml
```

Обычный Chrome: ЛКП — FAIL на ожидании результата после «Да», ЛКЗ — ошибка setup из-за перекрытия меню. Диагностический повтор тех же nodeid с наблюдением сети завершился **0 PASS, 2 FAIL**. Оба запроса без правок услуг содержали дробные значения во всех трёх `serviceCosts[].costPerService`, оба получили HTTP 400. Отчёт — `reports/ftl-copy-20261201-without-service-edits-diagnostic.xml`. Статус обоих сценариев остаётся BLOCKED. Изменённый код вызывается только этими двумя тестами.

## G4656eb694bdb — подтверждение создания грузоместа, 2026-12-01

Во всех восьми отчётах baseline позиционный XPath `CargoPlaceAdd.confirm_add_button` находил одну кнопку «Перейти к регистрации» с `displayed=False` и `enabled=True`. В каждом дайджесте была ровно одна видимая основная кнопка с текстом `OK`. В `pages/cargo_place_add_page.py` локатор уточнён по точному тексту `OK`. Три метода создания по-прежнему проверяют сообщение «Грузоместо успешно создано» перед кликом и используют штатное ожидание списка после него.

Запуски в локальной `.venv`, последовательно, на `--domain=com` с `HEADLESS=false`:

```powershell
$env:HEADLESS = 'false'
$representative = 'tests/test_cargo_place_operations.py::test_cargo_place_routing_lkz[lkz]'
$batch = @((Get-Content -Raw 'repair/batches/G4656eb694bdb.json' | ConvertFrom-Json).nodeid |
    Where-Object { $_ -notmatch 'test_cargo_place_routing_lkz\[lkz\]|test_ftl_request_republish_lke\[lke\]' })
$recheck = @(
    'tests/test_cargo_place_edit.py::test_cargo_place_edit_inner_lke[lke]'
    'tests/test_cargo_place_operations.py::test_cargo_place_routing_lke[lke]'
    'tests/test_cargo_place_operations.py::test_cargo_place_transfer_lkz[lkz]'
    'tests/test_request_ftl_add.py::test_ftl_request_no_publish_add_lkz[lkz]'
    'tests/test_cargo_place_edit.py::test_cargo_place_edit_lkz[lkz]'
)
.\.venv\Scripts\python.exe -m pytest $representative --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/cargo-place-confirm-20261201-representative-headed.xml
.\.venv\Scripts\python.exe -m pytest @batch --domain=com -q --tb=no -o addopts= --reruns 0 --junitxml=reports/cargo-place-confirm-20261201-batch.xml
.\.venv\Scripts\python.exe -m pytest @recheck --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/cargo-place-confirm-20261201-recheck.xml
```

Первый запуск представителя в песочнице остановился на старте Chrome с `SessionNotCreatedException` (`DevToolsActivePort`). После запуска вне песочницы представитель прошёл. В первом серийном прогоне два теста прошли, а четыре завершились ошибкой setup: `div.ant-modal-wrap[role="dialog"]` перехватил клик по кнопке бокового меню до перехода к грузоместам. Для проверки воспроизводимости эти четыре сценария повторены без изменения кода.

| nodeid | Итог | Наблюдение |
|---|---|---|
| `tests/test_cargo_place_add.py::test_cargo_place_inner_add_lke[lke]` | PASS | Серийный прогон |
| `tests/test_cargo_place_edit.py::test_cargo_place_edit_inner_lke[lke]` | FAIL | На повторе клик по `confirm_add_button` прошёл. Введённый код ТН ВЭД отсутствовал после сохранения и перезагрузки. |
| `tests/test_cargo_place_operations.py::test_cargo_place_routing_lke[lke]` | PASS | Повтор после ошибки setup |
| `tests/test_cargo_place_operations.py::test_cargo_place_routing_lkz[lkz]` | PASS | Представитель |
| `tests/test_cargo_place_operations.py::test_cargo_place_transfer_lke[lke]` | PASS | Серийный прогон |
| `tests/test_cargo_place_operations.py::test_cargo_place_transfer_lkz[lkz]` | PASS | Повтор после ошибки setup |
| `tests/test_request_ftl_add.py::test_ftl_request_no_publish_add_lkz[lkz]` | BLOCKED | Две ошибки setup: модальное окно перекрыло боковое меню. |
| `tests/test_request_ftl_add.py::test_ftl_request_republish_lke[lke]` | NOT RUN | Требуется подтвердить тестовых получателей публикации. |

Итог по уникальным nodeid группы — **5 PASS, 1 FAIL, 1 BLOCKED, 1 NOT RUN**. Клик по исправленному локатору прошёл в шести сценариях. Связанный контроль `tests/test_cargo_place_edit.py::test_cargo_place_edit_lkz[lkz]` с историческим PASS в Allure завершился ошибкой setup: заголовок модального окна перехватил клик по кнопке закрытия окна регистрации ЭПД.

Для оставшихся сценариев зафиксированы отдельные действия в `KNOWN_ISSUES.md`: проверить сохранение и отображение кода ТН ВЭД, состояние модального окна при входе и статус получателей публикации.

## G922e00083aaa — подтверждение сохранения пользователя, 2026-12-01

На `/profile/users/add` в ЛКЭ, ЛКП и ЛКЗ исходный XPath в `User.confirm_add_button` (имя в логах `confirm_button`) находил две основные кнопки. Во всех семи отчётах первая кнопка «Перейти к регистрации» имела `displayed=False`, вторая кнопка `OK` — `displayed=True`, обе имели `enabled=True`. Дайджест каждого падения содержал одну видимую `OK`. В `pages/user_add_page.py` локатор уточнён по точному тексту `OK`. Этот локатор используется после проверок сообщений об успешном создании и редактировании пользователя.

Проверки выполнялись последовательно в обычном Chrome из локальной `.venv` на STAGE с подтверждёнными тестовыми данными. Исходные `failures/` и `screens/` сохранены в `repair/baseline/20261201-131550/`. Текущие JSON десяти сценариев перед запуском сохранены в `reports/user-confirm-20261201-before/`.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
$nodes = @((Get-Content -Raw 'repair/batches/G922e00083aaa.json' | ConvertFrom-Json).nodeid)
$controls = @(
    'tests/test_user_add_lke.py::test_user_add_lke[lke]'
    'tests/test_user_operations_lke.py::test_user_group_lke[lke]'
    'tests/test_user_operations_lke.py::test_user_subdivision_lke[lke]'
)
.\.venv\Scripts\python.exe -m pytest $nodes[0] --domain=com -q --tb=short -o addopts= --reruns 0 --junitxml=reports/user-confirm-20261201-representative.xml
$remaining = @($nodes | Select-Object -Skip 1)
.\.venv\Scripts\python.exe -m pytest @remaining @controls --domain=com -q --tb=short --show-capture=no -o addopts= --reruns 0 --junitxml=reports/user-confirm-20261201-batch.xml
.\.venv\Scripts\python.exe -m pytest $nodes[0] --domain=com -q --tb=short --show-capture=no -o addopts= --reruns 0 --junitxml=reports/user-confirm-20261201-edo-repeat.xml
```

| nodeid группы | Статус | Наблюдение |
|---|---|---|
| `tests/test_user_add_lkp.py::test_user_add_lkp[lkp]` | BLOCKED_EDO | Первый запуск остановился при выборе роли под перекрытием окна «Регистрация в ЭПД». В единственном ручном повторе то же окно перехватило клик по пункту «Профиль». |
| `tests/test_user_add_lkz.py::test_user_add_lkz[lkz]` | PASS | Создание пользователя |
| `tests/test_user_edit_lke.py::test_first_user_edit_lke[lke]` | PASS | Создание и редактирование |
| `tests/test_user_edit_lke.py::test_user_responsible_fo_client_lke[lke]` | FAIL | Подтверждение создания прошло. Таймаут первого клика по `all_contractor_off_checkbox`. |
| `tests/test_user_edit_lke.py::test_user_responsible_fo_producer_lke[lke]` | FAIL | Подтверждение создания прошло. Таймаут первого клика по `all_contractor_off_checkbox`. |
| `tests/test_user_edit_lkp.py::test_user_edit_lkp[lkp]` | PASS | Создание и редактирование |
| `tests/test_user_edit_lkz.py::test_user_edit_lkz[lkz]` | PASS | Создание и редактирование |

Все три связанных контроля с историческим PASS в Allure завершились FAIL. В `tests/test_user_add_lke.py::test_user_add_lke[lke]` список подразделений был пуст при выборе «База». В `tests/test_user_operations_lke.py::test_user_subdivision_lke[lke]` список был пуст при выборе «второе подразделение». В `tests/test_user_operations_lke.py::test_user_group_lke[lke]` клик по `OK` прошёл, затем проверка группы после перезагрузки дала 0 совпадений из 2 ожидаемых. Общий серийный прогон без представителя — 4 PASS, 5 FAIL, 0 ошибок setup/teardown, 0 пропусков. Независимые причины и следующие шаги в `KNOWN_ISSUES.md` (`USER-RESPONSIBILITY-CHECKBOX`, `USER-SUBDIVISION-OPTIONS`, `USER-GROUP-PERSISTENCE`).

Итог по семи уникальным nodeid группы — **4 PASS, 2 FAIL, 1 BLOCKED_EDO, 0 NOT RUN**. Исправленный локатор отработал в шести сценариях группы. Актуальный итог по `test_user_add_lkp[lkp]` приведён в записи G922e00083aaa от 2026-12-04. Диагностику последующих падений вести по записям в `KNOWN_ISSUES.md`.

## G922e00083aaa — ответственность и контрольные тесты ЛКЭ, 2026-12-01

В карточках двух пользователей список назначенной ответственности был пуст. Единственный видимый чекбокс в шапке таблицы был отключён. В диалоге добавления ответственности старый позиционный XPath ЛКЭ выбирал скрытый `span`. После уточнения области до диалогов XPath находил две шапки: первая была скрыта, вторая видима. Пробные правки откатили после двух неудачных проверок на представителе, прежняя правка `confirm_add_button` сохранена. Следующий шаг описан в `USER-RESPONSIBILITY-CHECKBOX`.

В `tests/test_user_add_lke.py` для создания пользователя указано `AUTO_Test`. В `tests/test_user_operations_lke.py` для проверки смены используются `AUTO_Test` и подтверждённое второе подразделение `AUTO_math`. Тест проверяет сохранённое первое значение, его отсутствие после смены и наличие второго. Названия были локальными данными сценариев. Отдельная цепочка `tests/test_subdivision_lke.py` использует подразделение, которое создаёт сама. Фильтр пользователей ЛКЭ проверяет фиксированный состав другого подразделения, см. `USER-SUBDIVISION-OPTIONS`.

Запускали точные nodeid в обычном Chrome через `.venv\Scripts\python.exe`, `pytest.main` с `--domain=com -q --tb=line --show-capture=no -o addopts= --reruns 0`. Временные обёртки фиксировали состояние DOM, имена полей и статусы HTTP. Отчёты: `reports/user-lke-20261201-diagnostic.xml`, `reports/user-lke-20261201-representative.xml`, `reports/user-lke-20261201-batch.xml`. Действующий `BLOCKED_EDO` ЛКП в этой сессии не запускали.

При ошибке входа до `yield` фикстура `base_fixture` не доходит до `driver.quit()`, поэтому окна предыдущей проверки могут оставаться открытыми. Для последующих одиночных запусков используется временная обёртка, закрывающая только созданный ею драйвер в `finally`. Фикстура проекта не менялась.

| nodeid | Итог | Наблюдение |
|---|---|---|
| `tests/test_user_edit_lke.py::test_user_responsible_fo_client_lke[lke]` | BLOCKED | Две пробные правки не дали клика по шапке назначения. Selenium подтвердил скрытое первое совпадение. |
| `tests/test_user_edit_lke.py::test_user_responsible_fo_producer_lke[lke]` | BLOCKED | Исходный FAIL ответственности остаётся открытым. В новом прогоне окно ЭДО перекрыло боковое меню в setup. Повтор для этого nodeid не выполнялся. |
| `tests/test_user_add_lke.py::test_user_add_lke[lke]` | PASS | Создание пользователя с `AUTO_Test` прошло в серийном прогоне. |
| `tests/test_user_operations_lke.py::test_user_group_lke[lke]` | PASS (FLAKY_EDO) | После одного ручного повтора группа сохранилась после перезагрузки и исчезла после снятия. Исходная ошибка не воспроизвелась. |
| `tests/test_user_operations_lke.py::test_user_subdivision_lke[lke]` | PASS (FLAKY_EDO) | После одного ручного повтора подтвердились назначение `AUTO_Test` и смена на `AUTO_math`. |

Одиночные повторы выполнялись с теми же параметрами `pytest.main` и отдельными `--junitxml=reports/user-lke-20261201-group-repeat.xml` и `--junitxml=reports/user-lke-20261201-subdivision-repeat.xml`. У каждого повтора 1 PASS, 0 FAIL, 0 ошибок setup/teardown, 0 пропусков. Файлы `.jsonl` с теми же именами содержат наблюдения браузера. По группе прежние 4 PASS сохранены, 2 BLOCKED по ответственности и 1 BLOCKED_EDO по ЛКП. Контроли ЛКЭ — 3 PASS, из них 2 FLAKY_EDO.

## G04c12acb69f6, G6c08ceb28eb6, G1adcaf181084, G76e0bdac7040 — LTL и ЛУО, 2026-12-02

Во всех 11 исходных отчётах общий XPath основной кнопки Ant Design первым находил скрытую «Перейти к регистрации». Второе совпадение было видимо и доступно: `OK` в пяти сценариях создания, «Да» в пяти сценариях копирования, `OK` в сценарии копирования ЛУО под ЛКЭ. В последнем случае исходный скриншот и свежая диагностика показали диалог «Ошибка» с тремя сообщениями о недопустимом целом числе.

В `pages/tariff_ltl_add_page.py` и `pages/tariff_luo_add_page.py` кнопки уточнены по точным надписям. В шести сценариях копирования из `tests/test_tariff_edit_lke.py`, `tests/test_tariff_edit_lkp.py` и `tests/test_tariff_edit_lkz.py` «Да» подтверждает действие, затем проверяется «Тариф был успешно создан» и нажимается `OK`. Для ПРР под ЛКЭ генераторы дают целые суммы с прежними диапазонами, тем же способом, что у ЛКП.

Запуски шли последовательно в обычном Chrome из локальной `.venv` на STAGE `com`. Исходные `failures/` и `screens/` сохранены в `repair/baseline/20261201-131550/`. Доступные JSON этих сценариев перед запуском дополнительно сохранены в `reports/ltl-luo-20261202-before/`.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
$runner = Join-Path $env:TEMP 'vezubr-tariffs-20261202-runner.py'
.\.venv\Scripts\python.exe $runner @nodes --domain=com -q --tb=line --show-capture=no -o addopts= --reruns 0 --junitxml="reports/ltl-luo-20261202-$run.xml"
```

Временная обёртка передаёт точные nodeid в `pytest.main` и закрывает созданный браузер даже при ошибке setup. Первый отчёт `representatives.xml` сформирован с `--tb=short`. В нём создание и копирование LTL под ЛКЭ завершились ошибкой setup по `sidebar_button`, создание ЛУО под ЛКЭ прошло, копирование ЛУО под ЛКЭ показало диалог об ошибке целочисленных значений. По наблюдению пользователя две ошибки setup совпали с медленной загрузкой через VPN. В повторе `vpn-recheck.xml` создание LTL под ЛКЭ прошло, копирование дошло до «Сохранить» и завершилось таймаутом ожидания «Да». Журнал `vpn-recheck.log` подтвердил завершение процессов Chrome и ChromeDriver обоих повторов.

| Группа | nodeid | Итог | Наблюдение |
|---|---|---|---|
| G04c12acb69f6 | `tests/test_tariff_edit_lke.py::test_tariff_ltl_copy_lke[lke]` | FAIL | В повторе после «Сохранить» на форме оставался индикатор загрузки. Кнопка «Да» за 10 секунд не появилась. |
| G04c12acb69f6 | `tests/test_tariff_edit_lkp.py::test_tariff_ltl_copy_lkp[lkp]` | BLOCKED | Setup: таймаут `user_email_input`. |
| G04c12acb69f6 | `tests/test_tariff_edit_lkz.py::test_tariff_ltl_copy_lkz[lkz]` | BLOCKED | Setup: таймаут `sidebar_button`. |
| G6c08ceb28eb6 | `tests/test_tariff_ltl_add_lke.py::test_ltl_tariff_add_lke[lke]` | PASS | Повтор после ошибки setup. |
| G6c08ceb28eb6 | `tests/test_tariff_ltl_add_lkp.py::test_ltl_tariff_add_lkp[lkp]` | BLOCKED | Setup: таймаут `user_email_input`. |
| G1adcaf181084 | `tests/test_tariff_luo_add_lke.py::test_luo_tariff_add_lke[lke]` | PASS | Представитель. |
| G1adcaf181084 | `tests/test_tariff_luo_add_lkp.py::test_luo_tariff_add_lkp[lkp]` | BLOCKED | Setup: таймаут `user_email_input`. |
| G1adcaf181084 | `tests/test_tariff_luo_add_lkz.py::test_luo_tariff_add_lkz[lkz]` | BLOCKED | Setup: таймаут `user_email_input`. |
| G76e0bdac7040 | `tests/test_tariff_edit_lke.py::test_tariff_luo_copy_lke[lke]` | BLOCKED | Первый запуск подтвердил ошибку чисел. После исправления данных сценарий остановился в setup на `user_email_input`. |
| G76e0bdac7040 | `tests/test_tariff_edit_lkp.py::test_tariff_luo_copy_lkp[lkp]` | BLOCKED | Setup: таймаут `user_email_input`. |
| G76e0bdac7040 | `tests/test_tariff_edit_lkz.py::test_tariff_luo_copy_lkz[lkz]` | BLOCKED | Setup: таймаут `user_email_input`. |

Итог по 11 уникальным nodeid — **2 PASS, 1 FAIL, 8 BLOCKED, 0 NOT RUN**. В `reports/ltl-luo-20261202-batch.xml` восемь ошибок setup без пропусков. В `batch.log` подтверждено завершение восьми процессов Chrome и восьми процессов ChromeDriver. В первом запуске обёртка выполнила очистку, но её вывод попал в захват pytest, поэтому отдельной записи о PID для него нет. Видимое окно ЭДО в упавших сценариях не обнаружено. Связанные сценарии с историческим PASS в Allure вошли в выбранные группы. Вне групп найден прямой потребитель `test_ltl_tariff_add_lkz[lkz]`, у которого в Allure статус `broken` и есть исходное падение на ожидании сообщения после сохранения.

Следующий шаг после восстановления стабильного входа — проверить восемь сценариев, заблокированных в setup. Для LTL под ЛКЭ проверить, чем завершается запрос после «Сохранить» и появляется ли «Да» при стабильной загрузке. Проверка исправленных данных копирования ЛУО под ЛКЭ входит в восемь заблокированных сценариев.

## Повторная проверка восьми BLOCKED — 2026-12-02

Повторены только восемь nodeid из таблицы выше со статусом BLOCKED. Запуск последовательный в локальном Chrome с `HEADLESS=false` и `USE_SELENOID=false`. Временная обёртка сохранила состояние документа при ошибке setup, тексты видимых диалогов и завершение процессов. Код тестов и фикстур в этом повторе не менялся.

```powershell
$runner = Join-Path $env:TEMP 'vezubr-tariffs-20261202-blocked-runner.py'
.\.venv\Scripts\python.exe $runner @nodes --domain=com -q --tb=no --show-capture=no -o addopts= --reruns 0 --junitxml="reports/ltl-luo-20261202-blocked-$run.xml"
```

В `recheck.xml` зафиксированы 2 PASS, 2 FAIL и 4 ошибки setup. Для трёх ошибок setup журнал подтвердил, что окно «Регистрация в ЭПД» перекрыло боковое меню. Только эти три nodeid получили по одному ручному повтору в `edo-repeat.xml` (1 PASS, 2 FAIL). Журналы с теми же именами подтвердили закрытие Chrome и ChromeDriver во всех 11 попытках.

| Группа | nodeid | Итог | Наблюдение |
|---|---|---|---|
| G04c12acb69f6 | `tests/test_tariff_edit_lkp.py::test_tariff_ltl_copy_lkp[lkp]` | FAIL | В повторе после ЭДО приложение сообщило об удалении исходного тарифа №26680. Проверка ожидаемого сообщения завершилась таймаутом. |
| G04c12acb69f6 | `tests/test_tariff_edit_lkz.py::test_tariff_ltl_copy_lkz[lkz]` | FAIL | В повторе после ЭДО приложение сообщило об удалении исходного тарифа №26574. Проверка ожидаемого сообщения завершилась таймаутом. |
| G6c08ceb28eb6 | `tests/test_tariff_ltl_add_lkp.py::test_ltl_tariff_add_lkp[lkp]` | PASS | Создание прошло. |
| G1adcaf181084 | `tests/test_tariff_luo_add_lkp.py::test_luo_tariff_add_lkp[lkp]` | PASS | Создание прошло. |
| G1adcaf181084 | `tests/test_tariff_luo_add_lkz.py::test_luo_tariff_add_lkz[lkz]` | PASS (FLAKY_EDO) | Создание прошло после одного повтора. |
| G76e0bdac7040 | `tests/test_tariff_edit_lke.py::test_tariff_luo_copy_lke[lke]` | BLOCKED | До ввода логина Chrome показал внутреннюю страницу ошибки загрузки без формы. |
| G76e0bdac7040 | `tests/test_tariff_edit_lkp.py::test_tariff_luo_copy_lkp[lkp]` | FAIL | При сохранении три ошибки валидации целых чисел. |
| G76e0bdac7040 | `tests/test_tariff_edit_lkz.py::test_tariff_luo_copy_lkz[lkz]` | FAIL | При сохранении две ошибки валидации целых чисел. |

Итог по восьми уникальным nodeid — **3 PASS, 4 FAIL, 1 BLOCKED**, без пропусков. Скриншоты baseline для LTL и ЛУО под ЛКП показывают «Тариф был успешно создан» до клика «Да» и вопрос «Хотите удалить исходный тариф?». Это уточняет назначение кнопки, ошибочно принятой в предыдущем ремонте за подтверждение копирования. После обнаружения дополнительных запусков копирования не было. Следующие действия по копированию и проверке состояния исходников записаны в `KNOWN_ISSUES.md`.

## G76e0bdac7040 — повторная диагностика копирования ЛУО, 2026-12-02

Три точных nodeid по очереди запущены на STAGE в локальном Chrome с `HEADLESS=false` и `USE_SELENOID=false`. Временная обёртка останавливала сценарий перед кликом «Да», если он доходил до диалога результата. В каждом первичном запуске и в каждом из трёх разрешённых ручных повторов кабинет загрузился с HTTP 200, а окно «Регистрация в ЭПД» перехватило клик по боковому меню. Все шесть попыток остановились в setup. До сохранения ни одна попытка не дошла. Журналы подтвердили завершение Chrome и ChromeDriver во всех шести попытках.

```powershell
$nodes = @(
    'tests/test_tariff_edit_lke.py::test_tariff_luo_copy_lke[lke]'
    'tests/test_tariff_edit_lkp.py::test_tariff_luo_copy_lkp[lkp]'
    'tests/test_tariff_edit_lkz.py::test_tariff_luo_copy_lkz[lkz]'
)
$runner = Join-Path $env:TEMP 'vezubr-tariffs-20261202-luo-observe.py'
.\.venv\Scripts\python.exe $runner @nodes --domain=com -q --tb=no --show-capture=no -o addopts= --reruns 0 --junitxml=reports/luo-copy-20261202-observe.xml
.\.venv\Scripts\python.exe $runner @nodes --domain=com -q --tb=no --show-capture=no -o addopts= --reruns 0 --junitxml=reports/luo-copy-20261202-observe-edo-repeat.xml
```

Итог — **3 BLOCKED_EDO**. Для ЛКП и ЛКЗ сообщения валидации целых чисел остаются подтверждёнными результатами предыдущего прогона, их воспроизводимость повторно не проверена. В ЛКЭ прежняя ошибка загрузки страницы входа в этой серии не воспроизвелась. Код тестов и фикстур не менялся.

## Статистика подтверждённых падений из-за ЭДО по кабинетам

Посчитаны зафиксированные падения в сессиях ремонта и связанных контролях. Для включения требовалась связь ошибки с видимым окном «Регистрация в ЭПД» по журналу браузера, сохранённому отчёту или стеку метода закрытия этого окна. Падения с общим `ant-modal-wrap` без такой связи в таблицу не включены. Уникальность сценариев определяется по nodeid. Повтор того же сценария учитывается отдельной попыткой.

| Кабинет | Уникальных nodeid | Подтверждённых падений | Сценарии |
|---|---:|---:|---|
| ЛКП (`lkp`) | 3 | 5 | `test_user_add_lkp` (2), `test_tariff_ltl_copy_lkp` (1), `test_tariff_luo_copy_lkp` (2) |
| ЛКЗ (`lkz`) | 4 | 5 | `test_cargo_place_edit_lkz` (1), `test_luo_tariff_add_lkz` (1), `test_tariff_ltl_copy_lkz` (1), `test_tariff_luo_copy_lkz` (2) |
| ЛКЭ (`lke`) | 4 | 5 | `test_user_responsible_fo_producer_lke` (1), `test_user_group_lke` (1), `test_user_subdivision_lke` (1), `test_tariff_luo_copy_lke` (2) |

Источники в `reports/`: `user-confirm-20261201-representative-failure.json` и `user-confirm-20261201-edo-repeat.xml`, `user-lke-20261201-batch.xml` и `.jsonl`, `cargo-place-confirm-20261201-recheck.xml`, `ltl-luo-20261202-blocked-recheck.xml` и `.log`, оба отчёта `luo-copy-20261202-observe*.xml` и их журналы. Перехват подтверждён для всех трёх кабинетов. Частоты между ролями по этой выборке не сравниваются: запуски и целевые повторы распределены неравномерно, видимость окна проверялась не во всех прогонах.

## Повторная проверка четырёх групп LTL и ЛУО — 2026-12-02

Во всех 11 исходных отчётах общий XPath находил две основные кнопки. Первой была скрытая «Перейти к регистрации», второй — видимая «Да» в пяти отчётах копирования или `OK` в остальных. При создании `OK` закрывает сообщение об успехе. В одном отчёте копирования ЛУО под ЛКЭ `OK` закрывает ошибку валидации. Сохранены существующие точные локаторы `OK` в обоих PageObject.

В копировании LTL сообщение «Тариф был успешно создан» отображается до ответа на вопрос об удалении исходника. В `pages/tariff_ltl_add_page.py` добавлен локатор кнопки «Нет», ограниченный диалогом с этим вопросом. В `tests/test_tariff_edit_lke.py`, `tests/test_tariff_edit_lkp.py` и `tests/test_tariff_edit_lkz.py` сценарии LTL проверяют заголовок сообщения перед нажатием «Нет» и дожидаются списка через штатное ожидание. Уникальность XPath проверена на фрагменте с обеими кнопками диалога, скрытой кнопкой регистрации и посторонней кнопкой «Нет». Три ранее заблокированных сценария копирования ЛУО исключены по последнему статусу BLOCKED_EDO. Их ветка сохранения остаётся открытой задачей.

Запуски выполнены последовательно в обычном Chrome через локальную `.venv` и временную обёртку очистки. Исходные JSON и скриншоты сохранены отдельно в `repair/baseline/20261201-131550/`. В `representatives.xml` три представителя, в `batch.xml` пять остальных разрешённых nodeid, в `edo-repeat.xml` по одному ручному повтору пяти подтверждённых перехватов. Префикс отчётов и журналов — `reports/tariff-safe-copy-20261202-`.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
$runner = Join-Path $env:TEMP 'vezubr-tariffs-20261202-blocked-runner.py'
.\.venv\Scripts\python.exe $runner @nodes --domain=com -q --tb=no --show-capture=no -o addopts= --reruns 0 --junitxml="reports/tariff-safe-copy-20261202-$stage.xml"
```

| Группа | nodeid | Итог текущей проверки |
|---|---|---|
| G04c12acb69f6 | `tests/test_tariff_edit_lke.py::test_tariff_ltl_copy_lke[lke]` | BLOCKED_EDO |
| G04c12acb69f6 | `tests/test_tariff_edit_lkp.py::test_tariff_ltl_copy_lkp[lkp]` | BLOCKED_EDO |
| G04c12acb69f6 | `tests/test_tariff_edit_lkz.py::test_tariff_ltl_copy_lkz[lkz]` | PASS (FLAKY_EDO) |
| G6c08ceb28eb6 | `tests/test_tariff_ltl_add_lke.py::test_ltl_tariff_add_lke[lke]` | BLOCKED_EDO |
| G6c08ceb28eb6 | `tests/test_tariff_ltl_add_lkp.py::test_ltl_tariff_add_lkp[lkp]` | PASS |
| G1adcaf181084 | `tests/test_tariff_luo_add_lke.py::test_luo_tariff_add_lke[lke]` | PASS |
| G1adcaf181084 | `tests/test_tariff_luo_add_lkp.py::test_luo_tariff_add_lkp[lkp]` | PASS |
| G1adcaf181084 | `tests/test_tariff_luo_add_lkz.py::test_luo_tariff_add_lkz[lkz]` | BLOCKED_EDO |
| G76e0bdac7040 | `tests/test_tariff_edit_lke.py::test_tariff_luo_copy_lke[lke]` | NOT RUN, прежний BLOCKED_EDO |
| G76e0bdac7040 | `tests/test_tariff_edit_lkp.py::test_tariff_luo_copy_lkp[lkp]` | NOT RUN, прежний BLOCKED_EDO |
| G76e0bdac7040 | `tests/test_tariff_edit_lkz.py::test_tariff_luo_copy_lkz[lkz]` | NOT RUN, прежний BLOCKED_EDO |

Итог по 11 уникальным nodeid — **4 PASS, 0 FAIL, 4 BLOCKED_EDO, 3 NOT RUN**. Копирование LTL с выбором «Нет» прошло в ЛКЗ. Отдельная проверка записей исходных тарифов не выполнялась. Прямых потребителей изменённой ветки копирования LTL вне группы нет. Во всех 13 попытках Chrome и ChromeDriver завершились. Фикстуры не менялись. Следующий шаг для четырёх новых блокеров — проверка после устранения перекрытия ЭДО. Для копирования ЛУО перед следующим согласованным запуском требуется безопасная ветка сохранения исходника.

## G372c56fdec66, G31542dbe8b83, G909f0e4b6f18 — договоры и ДУ, 2026-12-02

В G372c56fdec66 и G31542dbe8b83 общий XPath первым выбирал скрытую кнопку ЭДО «Перейти к регистрации». В G909f0e4b6f18 позиционный XPath выбирал скрытую кнопку «Назначить тариф». В `pages/agreement_add_page.py` и `pages/extra_agreement_add_page.py` локаторы различают `OK` и «Назначить тариф» по точному тексту. Все три XPath выбирают по одному ожидаемому элементу на проверочном фрагменте со скрытыми кнопками. Исходные отчёты сохранены в `repair/baseline/20261201-131550/`. При продолжении ремонта они повторно не анализировались.

Первый запуск трёх представителей внутри песочницы дал три ошибки setup `SessionNotCreatedException`: Chrome завершался при создании сессии, до доступа к STAGE. Вне песочницы Chrome запустился. Последовательные запуски выполнены через локальную `.venv` с `HEADLESS=false` и `USE_SELENOID=false`. Временная обёртка проверяет уникальность целевой кнопки перед штатным кликом, закрывает драйвер и проверяет завершение Chrome и ChromeDriver. Она останавливает сценарии перед кликом прекращения договора или удаления ДУ. Такие остановки не считаются PASS.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
.\.venv\Scripts\python.exe reports/agreements-20261202-runner.py @nodes --domain=com -q --tb=short --show-capture=no -o addopts= --reruns 0 --junitxml="reports/agreements-20261202-$stage.xml"
```

Префикс отчётов и журналов — `reports/agreements-20261202-`. Метки запусков: `representatives` внутри песочницы, `visible` для представителей вне песочницы, `representatives-edo` для двух подтверждённых повторов, `batch` для восьми остальных nodeid, `batch-edo` для их подтверждённых повторов, `controls` для двух прямых потребителей с историческим PASS в Allure.


| Группа | nodeid | Итог на STAGE |
|---|---|---|
| G372c56fdec66 | `tests/test_agreement_add_lke.py::test_agreement_client_add_lke[lke]` | BLOCKED_EDO |
| G372c56fdec66 | `tests/test_agreement_add_lke.py::test_agreement_inter_contractor_add_lke[lke]` | BLOCKED_EDO |
| G372c56fdec66 | `tests/test_agreement_add_lke.py::test_agreement_producer_add_lke[lke]` | BLOCKED_EDO |
| G372c56fdec66 | `tests/test_agreement_add_lkp.py::test_agreement_client_add_lkp[lkp]` | BLOCKED_EDO |
| G372c56fdec66 | `tests/test_agreement_add_lkz.py::test_agreement_producer_add_lkz[lkz]` | BLOCKED_EDO |
| G31542dbe8b83 | `tests/test_tariff_attach_lke.py::test_tariff_attach_client_lke[lke]` | FAIL на `clients_list_button` до формы ДУ |
| G31542dbe8b83 | `tests/test_tariff_attach_lke.py::test_tariff_attach_inner_producer_lke[lke]` | BLOCKED_EDO |
| G31542dbe8b83 | `tests/test_tariff_attach_lkp.py::test_tariff_attach_client_lkp[lkp]` | BLOCKED_EDO |
| G31542dbe8b83 | `tests/test_tariff_attach_lkz.py::test_tariff_attach_producer_lkz[lkz]` | BLOCKED_EDO |
| G909f0e4b6f18 | `tests/test_extra_agreement_add_lke.py::test_extra_agreements_client_add_lke[lke]` | BLOCKED_EDO |
| G909f0e4b6f18 | `tests/test_extra_agreement_add_lkp.py::test_extra_agreements_client_add_lkp[lkp]` | BLOCKED_EDO |

По 11 уникальным nodeid — **0 PASS, 1 FAIL, 10 BLOCKED_EDO, 0 NOT RUN**. В 20 попытках видимое окно «Регистрация в ЭПД» перехватило клик по боковому меню в setup. Это первые запуски десяти nodeid и ровно один ручной повтор каждого. Одна попытка дошла до тела теста и упала на навигации. Все 21 пары процессов Chrome и ChromeDriver завершились. До изменённых локаторов сценарии не дошли. Следующий шаг — проверить локаторы после устранения блокера ЭДО и отдельно диагностировать раскрытие пункта «Заказчики». Ранее заблокированные сценарии из других групп не запускались.


### Контрольные сценарии

| nodeid | Покрытие изменённых локаторов | Итог на STAGE |
|---|---|---|
| `tests/test_extra_agreement_add_lke.py::test_extra_agreements_producer_add_lke[lke]` | `ExtraAgreementAdd.confirm_add_button` после «Назначить позже» | BLOCKED_EDO |
| `tests/test_tariff_attach_lke.py::test_tariff_attach_producer_lke[lke]` | `ExtraAgreementAdd.confirm_tariff_button` и `confirm_add_button` после назначения тарифа | BLOCKED_EDO |

Оба контроля ранее имели PASS в Allure. В `controls.xml` и `controls-edo.xml` по две ошибки setup. Для каждого контроля выполнен один ручной повтор. Все четыре пары процессов завершились. С учётом контролей проверено закрытие 25 сессий видимого Chrome.



## EDO-STAGE / SELENIUM-AUTH-CLEANUP — 2026-12-02

На ЛКЗ и ЛКЭ окно появлялось после открытия меню, примерно через 0,1 и 0,4 с по результатам опроса браузера. В итоговой трассе под всеми ролями кнопка закрытия была доступна во время `zoom-appear`. После окончания анимации штатный клик скрывал обёртку и маску. Причина единичного незакрытия в промежуточной проверке ЛКЭ отдельно не подтверждена.

В `base/base_class.py` поиск ограничен видимой обёрткой с точным заголовком. Метод ожидает конец анимации, уникальную видимую и доступную кнопку, повторно находит элементы при перерисовке и проверяет исчезновение обёртки. В `tests/base_test.py` убраны паузы 5 и 2 с. Локальное ожидание меню до 17 с сохраняет прежний запас загрузки и завершается по готовности. В одном входе ЛКЭ готовность заняла 10,23 с. После готовности оставлена 1 с на обнаружение окна. Клик по меню повторяется один раз, если при перехвате подтверждено и закрыто окно ЭПД. При ошибке setup созданный драйвер закрывается, исходное исключение пробрасывается.

Локальные проверки в Chrome — четыре успешных проверки метода и успешная проверка очистки при ошибке до `yield`. Две проверки повтора клика через подставные объекты прошли. На STAGE — 3 PASS коротких проверок ЛКЗ, ЛКЭ и ЛКП. Во всех трёх окно закрылось до меню, «Профиль» оставался доступен пять секунд, Chrome и ChromeDriver завершились. Отчёты — `reports/epd-20261202-local.log` и `reports/epd-20261202-verified-smoke.log`.

| nodeid | Setup / teardown | Полный сценарий |
|---|---|---|
| `tests/test_cargo_place_edit.py::test_cargo_place_edit_lkz[lkz]` | PASS / PASS | NOT RUN |
| `tests/test_tariff_edit_lke.py::test_tariff_luo_copy_lke[lke]` | PASS / PASS | NOT RUN |
| `tests/test_tariff_edit_lkp.py::test_tariff_luo_copy_lkp[lkp]` | PASS / PASS | NOT RUN |
| `tests/test_tariff_ltl_add_lkp.py::test_ltl_tariff_add_lkp[lkp]` | PASS / PASS | PASS |

Проверки шли последовательно в локальном Chrome с `HEADLESS=false` и `USE_SELENOID=false`. Локальная диагностика и повтор входа выполнялись командами `.venv\Scripts\python.exe -B .venv\epd-diagnostic-20261202.py local` и `.venv\Scripts\python.exe -B .venv\epd-diagnostic-20261202.py lkz lke lkp`. Для четырёх nodeid запуск — `.venv\Scripts\python.exe -B .venv\epd-pytest-check-20261202.py @epdNodes --domain=com --setup-only -q --tb=line --show-capture=no -o addopts= --reruns 0 -p no:cacheprovider`, где `@epdNodes` — nodeid из таблицы. Контроль ЛКП выполнен с теми же параметрами без `--setup-only`, с `--junitxml=reports/epd-20261202-lkp-control.xml`. Фактически 1 PASS, 0 FAIL, 0 ошибок, 0 пропусков. Фазы проверки в `reports/epd-20261202-pytest-setup.log`.

Следующий шаг — полные безопасные повторы ранее заблокированных бизнес-сценариев. Появление окна позже в теле теста и прямые повторные входы остаются открытой проверкой, см. `KNOWN_ISSUES.md`.


## EDO-STAGE — повтор исторической выборки, 2026-12-02

Исторический срез — 20 BLOCKED_EDO и 3 FLAKY_EDO по последней явно записанной исторической метке каждого nodeid. ЛУО в ЛКЗ ранее имел обе метки.

Setup, первая попытка — 23 попыток, 23 SETUP PASS. Вход подтверждён в 23. ЭПД замечено в 23, закрытие подтверждено в 23. Обе программы завершились в 23.

Setup, ручной повтор — 0 попыток

Полный запуск синтетических сценариев, первая попытка — 2 попыток, 2 PASS. Вход подтверждён в 2. ЭПД замечено в 2, закрытие подтверждено в 2. Обе программы завершились в 2.

Полный запуск, ручной повтор — 0 попыток

Полные тела 21 сценариев — NOT RUN. Автопроверка отклонила общий полный запуск: в выборку входят создание и изменения записей, удаление исходных тарифов, удаление ДУ и прекращение договоров. Продолжение полного прогона требует подтверждённых тестовых сущностей и безопасных веток для этих действий. Код сценариев и фикстур в проверке не менялся.

В выполненных проверках сбоев по другим причинам не зафиксировано.

| nodeid | До правки | Попытка | ЭПД появилось / закрылось | Вход | Setup или тест / тело | Chrome / ChromeDriver завершились | Причина |
|---|---|---:|---|---|---|---|---|
| `tests/test_user_add_lkp.py::test_user_add_lkp[lkp]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_user_operations_lke.py::test_user_group_lke[lke]` | FLAKY_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_user_operations_lke.py::test_user_subdivision_lke[lke]` | FLAKY_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_tariff_luo_add_lkz.py::test_luo_tariff_add_lkz[lkz]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_tariff_edit_lke.py::test_tariff_ltl_copy_lke[lke]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_tariff_edit_lkp.py::test_tariff_ltl_copy_lkp[lkp]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_tariff_edit_lkz.py::test_tariff_ltl_copy_lkz[lkz]` | FLAKY_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_tariff_ltl_add_lke.py::test_ltl_tariff_add_lke[lke]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_tariff_edit_lke.py::test_tariff_luo_copy_lke[lke]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_tariff_edit_lkp.py::test_tariff_luo_copy_lkp[lkp]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_tariff_edit_lkz.py::test_tariff_luo_copy_lkz[lkz]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_agreement_add_lke.py::test_agreement_client_add_lke[lke]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_agreement_add_lke.py::test_agreement_inter_contractor_add_lke[lke]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_agreement_add_lke.py::test_agreement_producer_add_lke[lke]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_agreement_add_lkp.py::test_agreement_client_add_lkp[lkp]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_agreement_add_lkz.py::test_agreement_producer_add_lkz[lkz]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_tariff_attach_lke.py::test_tariff_attach_inner_producer_lke[lke]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_tariff_attach_lkp.py::test_tariff_attach_client_lkp[lkp]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_tariff_attach_lkz.py::test_tariff_attach_producer_lkz[lkz]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_extra_agreement_add_lke.py::test_extra_agreements_client_add_lke[lke]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_extra_agreement_add_lkp.py::test_extra_agreements_client_add_lkp[lkp]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_extra_agreement_add_lke.py::test_extra_agreements_producer_add_lke[lke]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_tariff_attach_lke.py::test_tariff_attach_producer_lke[lke]` | BLOCKED_EDO | 1 | да / да | PASS | SETUP PASS / NOT RUN | да/да | — |
| `tests/test_tariff_ltl_add_lke.py::test_ltl_tariff_add_lke[lke]` | BLOCKED_EDO | 1 | да / да | PASS | PASS | да/да | — |
| `tests/test_tariff_luo_add_lkz.py::test_luo_tariff_add_lkz[lkz]` | BLOCKED_EDO | 1 | да / да | PASS | PASS | да/да | — |

Последовательный локальный Chrome, `HEADLESS=false`, `USE_SELENOID=false`. Setup: `.venv\Scripts\python.exe -B .venv\epd-recheck-20261202.py 1`. Обёртка передаёт точные nodeid из таблицы, `--domain=com --setup-only -q --tb=no --show-capture=no -o addopts= --reruns 0 -p no:cacheprovider`. Полные синтетические сценарии: `.venv\Scripts\python.exe -B .venv\epd-recheck-tariffs-20261202.py 1` с теми же параметрами без `--setup-only`. Аргумент `2` запускает один ручной повтор только при подтверждённом сбое ЭПД первой попытки. Появление и исчезновение окна фиксировались наблюдением DOM и отдельно по результату штатного метода закрытия. Отчёты: `reports/epd-recheck-20261202-*.jsonl`.

## G372c56fdec66, G31542dbe8b83, G909f0e4b6f18 — после исправления ЭПД, 2026-12-02

Ранее внесённые три локатора в `pages/agreement_add_page.py` и `pages/extra_agreement_add_page.py` проверены по текущему диффу. Текущий запуск проверяет навигацию и заполнение формы на STAGE до первого сохранения. Тесты выбирают существующих контрагентов по фиксированным ИНН, договор открывают по общему локатору, при назначении выбирают первый тариф. Назначение этих записей для тестов ожидает подтверждения пользователя. Обёртка останавливает вызовы сохранения договора и ДУ, удаления ДУ и прекращения договора до клика. Она использует текущие вход и фикстуру и отдельно проверяет завершение Chrome и ChromeDriver. Статус `SafetyStop` в JUnit — диагностическая остановка в теле сценария до записи.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
.\.venv\Scripts\python.exe reports/agreements-20261202-preflight-runner.py @nodes --domain=com -q --tb=line --show-capture=no -o addopts= --reruns 0 --junitxml="reports/agreements-20261202-preflight-$stage.xml"
```

Сначала проверены три представителя, затем запущены остальные восемь nodeid. Отчёты и журналы имеют префикс `reports/agreements-20261202-preflight-`.


| Группа | nodeid | Остановка перед кликом |
|---|---|---|
| G372c56fdec66 | `tests/test_agreement_add_lke.py::test_agreement_client_add_lke[lke]` | `add_agr_button` |
| G372c56fdec66 | `tests/test_agreement_add_lke.py::test_agreement_inter_contractor_add_lke[lke]` | `add_agr_button` |
| G372c56fdec66 | `tests/test_agreement_add_lke.py::test_agreement_producer_add_lke[lke]` | `add_agr_button` |
| G372c56fdec66 | `tests/test_agreement_add_lkp.py::test_agreement_client_add_lkp[lkp]` | `add_agr_button` |
| G372c56fdec66 | `tests/test_agreement_add_lkz.py::test_agreement_producer_add_lkz[lkz]` | `add_agr_button` |
| G31542dbe8b83 | `tests/test_tariff_attach_lke.py::test_tariff_attach_client_lke[lke]` | `add_extra_agr_button` |
| G31542dbe8b83 | `tests/test_tariff_attach_lke.py::test_tariff_attach_inner_producer_lke[lke]` | `add_extra_agr_button` |
| G31542dbe8b83 | `tests/test_tariff_attach_lkp.py::test_tariff_attach_client_lkp[lkp]` | `add_extra_agr_button` |
| G31542dbe8b83 | `tests/test_tariff_attach_lkz.py::test_tariff_attach_producer_lkz[lkz]` | `add_extra_agr_button` |
| G909f0e4b6f18 | `tests/test_extra_agreement_add_lke.py::test_extra_agreements_client_add_lke[lke]` | `add_extra_agr_button` |
| G909f0e4b6f18 | `tests/test_extra_agreement_add_lkp.py::test_extra_agreements_client_add_lkp[lkp]` | `add_extra_agr_button` |

Итог по 11 nodeid — **11 BLOCKED до подтверждения тестовых данных**, 0 PASS и 0 непредвиденных падений. В JUnit три и восемь `failures` соответственно, все вызваны `SafetyStop`; ошибок setup и пропусков нет. Навигация и заполнение формы прошли в 11 сценариях, в том числе в ранее упавшем на «Заказчиках» тесте. Перехватов ЭПД не было, повторов не потребовалось. Закрытие Chrome и ChromeDriver подтверждено для всех 11 попыток. Сохранение и три изменённых локатора требуют проверки после подтверждения тестовых данных. Контрольные сценарии за пределами групп отложены до возможности пройти изменённые шаги.


## G372c56fdec66, G31542dbe8b83, G909f0e4b6f18 — полный прогон, 2026-12-02

Владелец подтвердил штатные операции существующих сценариев на STAGE и постоянные правила добавлены в `AGENTS.md`. В `pages/agreement_page.py` удаление ДУ выбирает единственную кнопку в строке с номером, который сгенерировал текущий тест. Договоры перед прекращением проверяют номер на открытой карточке. Проверки результата сохранены. Код авторизации и базовый класс в этом прогоне не менялись.

Первый запуск трёх представителей дал два полных PASS, включая создание ДУ с назначением тарифа и создание с последующим удалением ДУ в ЛКП. Локаторы `OK` и «Назначить тариф» были уникальны, видимы и доступны. Сценарий договора в ЛКЭ успешно создал договор и нажал `OK`. При прекращении открылся диалог «Да» / «Нет», а существующий тест проверил дату без подтверждения. В `AgreementAdd` добавлен локатор подтверждения, пять сценариев завершения договора нажимают «Да» до исходной проверки даты.

Запуски шли последовательно в видимом Chrome. Временная обёртка проверяет уникальность исправленных локаторов и закрытие процессов после teardown. Полный сценарий выполняется без остановок после сохранения.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
.\.venv\Scripts\python.exe reports/agreements-20261202-full-runner.py @nodes --domain=com -q --tb=short --show-capture=no -o addopts= --reruns 0 --junitxml="reports/agreements-20261202-full-$stage.xml"
```


| Группа | nodeid | Итог | Отчёт |
|---|---|---|---|
| G372c56fdec66 | `tests/test_agreement_add_lke.py::test_agreement_client_add_lke[lke]` | PASS | `termination.xml` |
| G372c56fdec66 | `tests/test_agreement_add_lke.py::test_agreement_inter_contractor_add_lke[lke]` | PASS | `batch.xml` |
| G372c56fdec66 | `tests/test_agreement_add_lke.py::test_agreement_producer_add_lke[lke]` | PASS | `navigation.xml` |
| G372c56fdec66 | `tests/test_agreement_add_lkp.py::test_agreement_client_add_lkp[lkp]` | PASS | `batch.xml` |
| G372c56fdec66 | `tests/test_agreement_add_lkz.py::test_agreement_producer_add_lkz[lkz]` | PASS | `navigation.xml` |
| G31542dbe8b83 | `tests/test_tariff_attach_lke.py::test_tariff_attach_client_lke[lke]` | PASS | `representatives.xml` |
| G31542dbe8b83 | `tests/test_tariff_attach_lke.py::test_tariff_attach_inner_producer_lke[lke]` | PASS | `batch.xml` |
| G31542dbe8b83 | `tests/test_tariff_attach_lkp.py::test_tariff_attach_client_lkp[lkp]` | PASS | `batch.xml` |
| G31542dbe8b83 | `tests/test_tariff_attach_lkz.py::test_tariff_attach_producer_lkz[lkz]` | PASS | `batch.xml` |
| G909f0e4b6f18 | `tests/test_extra_agreement_add_lke.py::test_extra_agreements_client_add_lke[lke]` | PASS | `batch.xml` |
| G909f0e4b6f18 | `tests/test_extra_agreement_add_lkp.py::test_extra_agreements_client_add_lkp[lkp]` | PASS | `representatives.xml` |

При первом запуске восьми остальных nodeid шесть прошли, а два сценария подрядчика под ЛКЭ и ЛКЗ остановились до формы: центр пункта меню «Подрядчики» перекрывал контент страницы. В `pages/sidebar.py` добавлено ожидание, пока пункт начнёт принимать клик. Оно используется только в двух затронутых сценариях и заканчивается штатным кликом. Оба полных повтора прошли. Итог по целевым группам — **11 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Префикс отчётов и журналов — `reports/agreements-20261202-full-`.


### Контрольные сценарии

| nodeid | Покрытие | Итог |
|---|---|---|
| `tests/test_extra_agreement_add_lke.py::test_extra_agreements_producer_add_lke[lke]` | `OK` и удаление ДУ по номеру | PASS |
| `tests/test_extra_agreement_add_lke.py::test_extra_agreements_inner_contractor_add_lke[lke]` | `OK` и удаление ДУ по номеру | PASS |
| `tests/test_tariff_attach_lke.py::test_tariff_attach_producer_lke[lke]` | «Назначить тариф» и `OK` | PASS |

В `full-controls.xml` три PASS. Вне выбранных групп сценарий удаления ДУ в ЛКЗ с историческим FAIL не запускался. Все 17 сессий Chrome и ChromeDriver завершились. В итоговых попытках нет ошибок setup/teardown, пропусков или перехватов ЭПД. `git diff --check` прошёл.

## Gaf27c2e1616b и G88bb530fd1c3 — TransportAdd, 2026-12-02

Во всех пяти исходных отчётах XPath `select_button` совпал с 0 элементами. Четыре сценария открывали «Добавить Тягач», одиночный `G88bb530fd1c3` — «Добавить Полуприцеп». Оба шага выбора в этих сценариях искали кнопку в списке водителей. В `tests/test_vehicle_add_lke.py` и `tests/test_vehicle_add_lkp.py` вызовы переведены на существующие `select_tractor_button` и `select_trailer_button` соответственно. Все пять исходных JSON и скриншоты сохранены в `repair/baseline/20261201-131550/`.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
.\.venv\Scripts\python.exe -B -m pytest @nodes --domain=com -q --tb=line --show-capture=no -o addopts= --reruns 0 -p no:cacheprovider --junitxml="reports/transport-20261202-stage-$stage.xml"
```

В `representative` запущена первая строка, в `batch` — остальные шесть в порядке таблицы, в `recheck` — две строки с первым FAIL. Запуски последовательные, от setup до teardown. Две предварительные попытки запустить представителя в ограниченной среде завершились ошибкой Chrome в setup. Для рабочих прогонов использовано разрешение на локальный Chrome.

| Группа | nodeid | Первый прогон STAGE | Итог |
|---|---|---|---|
| Gaf27c2e1616b | `tests/test_vehicle_add_lke.py::test_trailer_add_lke[lke]` | PASS | PASS |
| Gaf27c2e1616b | `tests/test_vehicle_add_lke.py::test_trailer_inner_add_lke[lke]` | FAIL на навигации | PASS в ручном повторе |
| Gaf27c2e1616b | `tests/test_vehicle_add_lkp.py::test_trailer1_add_lkp[lkp]` | PASS | PASS |
| Gaf27c2e1616b | `tests/test_vehicle_add_lkp.py::test_trailer2_add_lkp[lkp]` | PASS | PASS |
| G88bb530fd1c3 | `tests/test_vehicle_add_lkp.py::test_tractor2_add_lkp[lkp]` | PASS | PASS |
| Контроль | `tests/test_vehicle_add_lke.py::test_tractor2_add_lke[lke]` | PASS | PASS |
| Контроль | `tests/test_vehicle_add_lkp.py::test_tractor1_add_lkp[lkp]` | FAIL из-за ЭПД | PASS (FLAKY_EDO) |

Итог по целевым группам — 5 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN. Контроль — 2 PASS, один после перехвата ЭПД. Ручные повторы полностью прошли без изменений кода. Оба отдельных сбоя описаны в `KNOWN_ISSUES.md`. Для этой группы прогон завершён. При повторном сбое навигации проверить, какой элемент принимает клик по пункту меню.

## Gec5760bd7e66 и G0924a5622fba — Company, 2026-12-02

В исходных отчётах позиционный `ok_button` для создания подразделения выбирал скрытую кнопку «Перейти к регистрации». `click_ok` для назначения пользователя совпадал и с этой скрытой кнопкой, и с видимой `OK`. В `pages/settings_company_page.py` оба XPath ищут `OK` в блоке кнопок диалога. Проверки сообщений сохранены.

| Группа | nodeid | Итог | JUnit |
|---|---|---|---|
| Gec5760bd7e66 | `tests/test_subdivision_lke.py::test_create_subdivision_lke[lke]` | PASS | `create-first` |
| Gec5760bd7e66 | `tests/test_subdivision_lkp.py::test_create_subdivision_lkp[lkp]` | PASS | `create-assign` |
| Gec5760bd7e66 | `tests/test_subdivision_lkz.py::test_create_subdivision_lkz[lkz]` | PASS | `create-assign` |
| G0924a5622fba | `tests/test_subdivision_lke.py::test_accept_user_to_division_lke[lke]` | PASS | `create-assign` |
| G0924a5622fba | `tests/test_subdivision_lkp.py::test_accept_user_to_division_lkp[lkp]` | PASS | `create-assign` |
| G0924a5622fba | `tests/test_subdivision_lkz.py::test_accept_user_to_division_lkz[lkz]` | PASS | `create-assign` |

Последовательные полные прогоны, локальный Chrome, `HEADLESS=false`, `USE_SELENOID=false`. Сначала создание в ЛКЭ. Затем назначение в ЛКЭ, создание и назначение в ЛКП, создание и назначение в ЛКЗ. Исторический baseline сохранён в `repair/baseline/20261201-131550/`, копии соответствующих текущих артефактов лежат в `reports/company-20261202-before/`.

```powershell
.\.venv\Scripts\python.exe -B -m pytest @nodes --domain=com -q --tb=line --show-capture=no -o addopts= --reruns 0 -p no:cacheprovider --junitxml="reports/company-20261202-$stage.xml"
```

Обе группы полностью прошли. Следующий шаг — редактирование и удаление этих подразделений.

## Gb26e3d0b7cce — Company, 2026-12-02

Исходный `del_confirm` выбирал скрытую кнопку регистрации. В `pages/settings_company_page.py` подтверждение ищет «Да» в блоке кнопок диалога, а редактирование и удаление требуют одну кнопку в строке с точным названием и системным ID. В `tests/test_subdivision_lke.py`, `tests/test_subdivision_lkp.py` и `tests/test_subdivision_lkz.py` редактирование начинается со строки, созданной предыдущим сценарием роли, и записывает новый уникальный ID. Удаление выполняется по новым реквизитам. В ЛКЭ перед перезагрузкой добавлено ожидание строки с сохранёнными реквизитами. Проверки результата сохранены.

| Группа | nodeid | Первый прогон | Итог | JUnit итоговой попытки |
|---|---|---|---|---|
| Gb26e3d0b7cce | `tests/test_subdivision_lkp.py::test_edit_subdivision_lkp[lkp]` | FAIL, занят `0055` | PASS | `edit-recheck` |
| Gb26e3d0b7cce | `tests/test_subdivision_lkz.py::test_edit_subdivision_lkz[lkz]` | PASS | PASS | `edit-batch` |
| Контроль | `tests/test_subdivision_lke.py::test_edit_subdivision_lke[lke]` | FAIL, после обновления осталась прежняя строка | PASS | `control-recheck` |

Команда и настройки STAGE те же, что для создания и назначения. Последовательность запусков соответствует отчётам `edit-first`, `edit-recheck`, `edit-batch` (ЛКЗ, затем ЛКЭ), `control-recheck`. Все итоговые тесты прошли от setup до teardown, без автоматических повторов и пропусков. По трём целевым группам **8 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Контроль ЛКЭ — **1 PASS**. Обе причины первых падений и соседние одиночные группы описаны в `KNOWN_ISSUES.md`. Для `Company` проверка завершена. Сценарии назначения и редактирования по-прежнему используют подготовленные предыдущими сценариями подразделения роли.

## G960537299375 — Registration, 2026-12-02

Во всех шести исходных отчётах форма оставалась открытой с пустым КПП и ошибкой валидации. После заполнения КПП стенд потребовал дождаться проверки уникальности ИНН. В `pages/registration_page.py` добавлен ввод синтетического КПП с префиксом сгенерированного ИНН, ввод обоих полей перенесён в начало формы, перед отправкой добавлено ожидание окончания проверки ИНН. Все шесть сценариев дошли до диалога успеха с одинаковым расширенным текстом. Ожидание обновлено с сохранением точного сравнения. В `tests/test_registration_new.py` передаётся параметр стенда для проверки домена ссылки сброса пароля до перехода по ней.

| nodeid | Итоговая попытка |
|---|---|
| `tests/test_registration_new.py::test_simple_registration_new_lkz_with_email[without_login]` | FAIL / BLOCKED — письмо не получено за 60 с |
| `tests/test_registration_new.py::test_registration_new_lkp_by_lkz_link[via_link]` | FAIL / BLOCKED — `mail.tm /accounts` вернул HTTP 504 |
| `tests/test_registration_new.py::test_registration_new_lkz_with_email1[via_link]` | FAIL / BLOCKED — письмо не получено за 60 с |
| `tests/test_registration_new.py::test_reset_password_lke[without_login]` | FAIL / BLOCKED — письмо не получено за 60 с |
| `tests/test_registration_new.py::test_reset_password_lkz[without_login]` | FAIL / BLOCKED — письмо не получено за 60 с |
| `tests/test_registration_new.py::test_simple_registration_new_lke_with_email[without_login]` | FAIL / BLOCKED — письмо не получено за 60 с |

Представитель запущен первым. Остальные nodeid выполнялись последовательно в обычном Chrome (`HEADLESS=false`). В итоговой выборке `$nodes` — точные nodeid из таблиц этой секции в указанном порядке.

```powershell
.\.venv\Scripts\python.exe -m pytest @nodes --domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no --junitxml=reports/registration-20261202-exact-batch.xml
```

Первый запуск в песочнице завершился ошибкой старта Chrome в setup. Повторы с обычным Chrome стартовали успешно. Промежуточные отчёты сохранены под тем же префиксом. Отдельный повтор представителя с новым текстом получил HTTP 504 от `mail.tm /domains` до заполнения формы.

### Связанные одиночные падения Registration

| Группа | nodeid | Итоговая попытка |
|---|---|---|
| G331b31e3de6c | `tests/test_registration_new.py::test_registration_new_lkp_by_expeditor_link[via_link]` | FAIL — `create_account` вернул `None`, при вводе email возник `TypeError` |
| G50cbfbdf6f6d | `tests/test_registration_new.py::test_reset_password_lkp[without_login]` | FAIL / BLOCKED — временный почтовый ящик не создан |
| G93dd344b5d19 | `tests/test_registration_new.py::test_simple_registration_new_lkp_with_email[without_login]` | FAIL / BLOCKED — письмо не получено за 60 с |

Итог `registration-20261202-exact-batch.xml`: **0 PASS, 9 FAIL**, из них шесть целевых и три одиночных. Ошибок setup/teardown, пропусков и автоматических повторов нет. Пять целевых тестов и один одиночный прошли отправку формы и открыли подтверждение email. До проверки входа и сброса пароля тесты не дошли. Для одиночных исходных падений подтверждён другой шаг отказа: создание почтового ящика.

Диагностический полный повтор представителя получил `201` на создание ящика и `200` на получение токена. При чтении писем 23 ответа `200` содержали 0 писем и 6 ответов имели статус `429`. Повтор завершился тем же таймаутом и итог по nodeid не изменил. Отчёт и обезличенные счётчики — `reports/registration-20261202-mail-probe.{xml,log}`. Следующий шаг — сверить журнал доставки письма со стороны STAGE и повторить целевые тесты после восстановления доставки. Статистика pytest: **0 PASS, 6 FAIL / BLOCKED, 0 NOT RUN** по целевой группе.

## G960537299375 — случайный КПП и повтор Registration, 2026-12-03

Обязательность КПП подтверждена владельцем на STAGE. В `pages/registration_page.py` добавлен `Registration.generate_kpp(inn)`. Для сгенерированного ИНН юрлица первые четыре цифры КПП берутся из ИНН, код причины — `01`, порядковый номер случайный в диапазоне `001`–`999`. Проверены 500 сгенерированных пар, сохранение начального нуля и отклонение ИНН в неверном формате. Все девять актуальных сценариев используют `fill_registration_form` с единым локатором по подписи «КПП».

Удалён `tests/test_registration.py` по разрешению владельца. Закомментированные `test_registration_new_lkz`, `test_registration_new_lke`, `test_registration_new_lkp`, `test_create_inner_client` и `test_create_inner_producer` учтены как **5 OBSOLETE**. В актуальном файле pytest собирает 9 тестов.

| Группа | nodeid | Итог |
|---|---|---|
| G960537299375 | `tests/test_registration_new.py::test_simple_registration_new_lkz_with_email[without_login]` | FAIL / BLOCKED — письмо не получено |
| G960537299375 | `tests/test_registration_new.py::test_registration_new_lkp_by_lkz_link[via_link]` | FAIL / BLOCKED — письмо не получено |
| G960537299375 | `tests/test_registration_new.py::test_registration_new_lkz_with_email1[via_link]` | FAIL / BLOCKED — письмо не получено |
| G960537299375 | `tests/test_registration_new.py::test_reset_password_lke[without_login]` | FAIL / BLOCKED — письмо не получено |
| G960537299375 | `tests/test_registration_new.py::test_reset_password_lkz[without_login]` | FAIL — после ввода кода не открыт экран входа |
| G960537299375 | `tests/test_registration_new.py::test_simple_registration_new_lke_with_email[without_login]` | PASS |
| G331b31e3de6c | `tests/test_registration_new.py::test_registration_new_lkp_by_expeditor_link[via_link]` | FAIL — после ввода кода не открыт экран входа |
| G50cbfbdf6f6d | `tests/test_registration_new.py::test_reset_password_lkp[without_login]` | FAIL — после ввода кода не открыт экран входа |
| G93dd344b5d19 | `tests/test_registration_new.py::test_simple_registration_new_lkp_with_email[without_login]` | FAIL — после ввода кода не открыт экран входа |

Запуск в обычном локальном Chrome (`HEADLESS=false`, `USE_SELENOID=false`), последовательно, от setup до teardown. `.venv\Scripts\python.exe -c $probe` вызвал `pytest.main` с точными nodeid из таблицы в указанном порядке и параметрами `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no --junitxml=reports/registration-20261203-kpp.xml`. Временные обёртки сняли обезличенные данные по локатору и HTTP-ответам в `reports/registration-20261203-kpp.jsonl`.

Итог pytest — **1 PASS, 8 FAIL, 0 ошибок setup/teardown, 0 пропусков, 0 NOT RUN**. Все девять нашли одно видимое и доступное поле, заполнили КПП в нужном формате с тем же кодом инспекции и прошли проверку сообщения об успешной регистрации. Четыре из восьми FAIL связаны с ожиданием письма, остальные четыре — с переходом на вход после ввода кода. Следующие проверки доставки и диалога зафиксированы в `KNOWN_ISSUES.md`.

## Registration — закрытие диалога подтверждения email, 2026-12-03

В `pages/registration_page.py` кнопка отправки кода выбирается по тексту «Подтвердить email», а `OK` — по тексту внутри блока кнопок диалога. После отправки кода метод ждёт `OK` или доступную форму входа. Если показан диалог, метод закрывает его штатным кликом и ждёт доступное поле email на форме входа. Код подтверждения скрыт во вводе и исключён из вложений Allure. Методы генерации ИНН, КПП и заполнения формы в этом ремонте не менялись.

Первый полный прогон четырёх приоритетных nodeid: **4 FAIL** на ожидании первого письма в течение 60 секунд, до ввода кода. `reports/registration-confirm-20261203-priority.xml`. Затем все девять запущены последовательно в обычном локальном Chrome с `HEADLESS=false`, `USE_SELENOID=false`. Диагностический вызов `pytest.main` использовал точные nodeid и параметры `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no --junitxml=reports/registration-confirm-20261203-matrix.xml`. Сводка почтовых HTTP-статусов и шагов подтверждения — `reports/registration-confirm-20261203-matrix.jsonl`.

| Проверка | nodeid | Итог серии |
|---|---|---|
| Повтор после почтового сбоя | `tests/test_registration_new.py::test_simple_registration_new_lkz_with_email[without_login]` | FAIL — таймаут `repeat_password_input` |
| Повтор после почтового сбоя | `tests/test_registration_new.py::test_registration_new_lkp_by_lkz_link[via_link]` | FAIL / BLOCKED — письмо не получено |
| Повтор после почтового сбоя | `tests/test_registration_new.py::test_registration_new_lkz_with_email1[via_link]` | FAIL / BLOCKED — письмо не получено |
| Повтор после почтового сбоя | `tests/test_registration_new.py::test_reset_password_lke[without_login]` | FAIL / BLOCKED — письмо не получено |
| Контроль | `tests/test_registration_new.py::test_simple_registration_new_lke_with_email[without_login]` | FAIL / BLOCKED — ящик не создан, `/accounts` вернул 422 и 429 |
| Приоритет | `tests/test_registration_new.py::test_reset_password_lkz[without_login]` | FAIL / BLOCKED — письмо не получено |
| Приоритет | `tests/test_registration_new.py::test_registration_new_lkp_by_expeditor_link[via_link]` | FAIL / BLOCKED — письмо не получено |
| Приоритет | `tests/test_registration_new.py::test_reset_password_lkp[without_login]` | FAIL / BLOCKED — HTTP 429 от `/domains` при создании ящика |
| Приоритет | `tests/test_registration_new.py::test_simple_registration_new_lkp_with_email[without_login]` | FAIL / BLOCKED — письмо не получено |

Итог серии pytest: **0 PASS, 9 FAIL, 0 NOT RUN**, без пропусков, автоматических повторов и ошибок setup/teardown. На локальной модели проверены оба перехода и однозначность локаторов в диалоге. Изменённый шаг на STAGE остался непроверенным: ни один сценарий этой серии не получил первого письма. Сбой почты зафиксирован отдельно в `KNOWN_ISSUES.md`.

В полном повторе `test_simple_registration_new_lkz_with_email[without_login]` форма прошла, таймаут поля пароля не воспроизвёлся. Тест завершился FAIL на ожидании письма. Отчёт и статусы — `reports/registration-confirm-20261203-form-recheck.{xml,jsonl}`. По последней попытке каждого из девяти nodeid: **0 PASS, 9 FAIL / BLOCKED**. Семь таймаутов доставки, два сбоя создания ящика. Следующий шаг — повтор четырёх приоритетных тестов после восстановления доставки письма со STAGE.

## Registration — диагностика mail.tm, 2026-12-03

Все девять сценариев создают отдельный `MailTmAPI`, используют один подтверждённый адрес для формы и входа и читают первое письмо тем же клиентом. Три сценария восстановления также используют этот адрес при запросе сброса и тот же клиент для нового письма. В исторических диагностических JSONL зафиксированы 5 получивших письмо сценариев из 9 в серии `registration-20261203-kpp` и 0 из 9 в серии `registration-confirm-20261203-matrix`. У получивших письмо и у дожидавшихся письма создание и авторизация ящика в серии `kpp` совпадали по последовательности и успешным HTTP-статусам. Исторические JSONL не содержат домена, ID ящика или замера интервала между запросами, поэтому сравнить их задним числом нельзя.

Сверены [домен](https://docs.mail.tm/api/domains), [аккаунт и `/me`](https://docs.mail.tm/api/accounts), [Bearer](https://docs.mail.tm/getting-started/authentication), [ошибки и лимит](https://docs.mail.tm/getting-started/error-handling), [структура писем](https://docs.mail.tm/api/messages) и [события Mercure SSE](https://docs.mail.tm/api/webhooks). Обычный опрос с интервалом 2 с даёт около 0,5 запроса/с на ящик, а создание ящика короткой последовательностью идёт отдельными шагами. Ответы `429` наблюдаются и в одиночном опросе. Суммарная нагрузка на публичный IP неизвестна. Mercure оставлен как возможность для будущей диагностики. Независимое SMTP-письмо показывает, что REST достаточно для наблюдения фактической доставки.

В `pages/registration_page.py` выбор ограничен активным публичным доменом. Сгенерированный адрес сохраняется для повторов создания и выдачи токена. `/me` проверяет ID, адрес и состояние ящика. HTTP-таймауты ограничены, `429` учитывает `Retry-After`, повторяются временные сетевые ошибки и `5xx` на том же шаге. Два опроса сведены в общий, со сроком в 60 с и диагностикой по `hydra:member`. Восстановление пропускает уже обработанные ID и ищет ссылку в тексте и всех частях HTML с декодированием сущностей. Журнал содержит время, этап, ID ящика, HTTP-статус и число писем. Пароли, токены, код, содержание письма и ссылка сброса исключены из новой диагностики и прежних почтовых вложений Allure. Генераторы ИНН/КПП, заполнение формы и вход не менялись. Локально проверены фильтрация доменов, `/me`, адрес при повторах, `429`, `504`, сетевой сбой, чтение кода и ссылки.

Отдельная проверка `reports/mailtm-20261203-api-before.log` получила единственный активный публичный домен `euploading.com`, успешные `/accounts`, `/token`, `/me` и пустой новый ящик. Отправка независимого контрольного письма на опубликованный MX прошла. Письмо было в `hydra:member`, в `/messages/{id}` совпал адрес получателя, а `accountId` оказался ссылкой `/accounts/{id}`. Проверка нового клиента — `reports/mailtm-20261203-control-verified.log`. Веб-интерфейс открыт и вход проверен штатным способом, но отобразить этот же ящик и его контрольное письмо не удалось (`reports/mailtm-20261203-control-web-final-compare.log`).

| nodeid | Первый полный прогон | Диагностический полный повтор |
|---|---|---|
| `tests/test_registration_new.py::test_simple_registration_new_lke_with_email[without_login]` | FAIL / BLOCKED — нет письма за 60 с, при опросе 429 и `ReadTimeout` | FAIL / BLOCKED — нет письма за 60 с, контроль в том же ящике получен за 2,3 с |
| `tests/test_registration_new.py::test_reset_password_lkz[without_login]` | FAIL / BLOCKED — нет первого письма за 60 с, при опросе 429 | FAIL / BLOCKED — нет первого письма за 60 с, контроль в том же ящике получен за 2,3 с |

Два последовательных запуска в обычном локальном Chrome, `HEADLESS=false`, `USE_SELENOID=false`. Диагностический `pytest.main` получил оба точных nodeid в указанном порядке и параметры `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no` с JUnit и INFO-журналом. Отчёты и HTTP-логи: `reports/mailtm-20261203-{representatives,same-inbox}.{xml,http.log}`. В каждом отчёте 2 FAIL и 0 ошибок setup/teardown или пропусков. По уникальным nodeid **0 PASS, 2 FAIL / BLOCKED, 7 NOT RUN**. У всех четырёх попыток адрес формы совпал с адресом `/me`. Ни одна не дошла до ввода кода, закрытия диалога, входа или запроса второго письма. Оставшиеся семь отложены до первого полного PASS регистрации и восстановления. Для продолжения нужны журнал очереди исходящих писем STAGE и ответ SMTP.


## Registration — FIXED_PENDING_BACKEND, 2026-12-03

Разработчики подтвердили дефект отправки писем на DEV и STAGE. Исправления автоматизации внесены. Сверено с исходными JSON в `repair/baseline/20261201-131550/failures`: все девять актуальных nodeid совпали среди 178 уникальных падений.

| nodeid | Статус ремонта |
|---|---|
| `tests/test_registration_new.py::test_registration_new_lkp_by_expeditor_link[via_link]` | FIXED_PENDING_BACKEND |
| `tests/test_registration_new.py::test_registration_new_lkp_by_lkz_link[via_link]` | FIXED_PENDING_BACKEND |
| `tests/test_registration_new.py::test_registration_new_lkz_with_email1[via_link]` | FIXED_PENDING_BACKEND |
| `tests/test_registration_new.py::test_reset_password_lke[without_login]` | FIXED_PENDING_BACKEND |
| `tests/test_registration_new.py::test_reset_password_lkp[without_login]` | FIXED_PENDING_BACKEND |
| `tests/test_registration_new.py::test_reset_password_lkz[without_login]` | FIXED_PENDING_BACKEND |
| `tests/test_registration_new.py::test_simple_registration_new_lke_with_email[without_login]` | FIXED_PENDING_BACKEND |
| `tests/test_registration_new.py::test_simple_registration_new_lkp_with_email[without_login]` | FIXED_PENDING_BACKEND |
| `tests/test_registration_new.py::test_simple_registration_new_lkz_with_email[without_login]` | FIXED_PENDING_BACKEND |

Учёт выполненных работ: **9 из 178 — FIXED_PENDING_BACKEND**, отдельная категория. Эти девять не прибавлены к числу фактических PASS. Исторические результаты pytest сохранены. После исправления backend выполнить полные прогоны всех девяти nodeid на STAGE (`--domain=com`) от setup до teardown, включая подтверждение email, вход и восстановление пароля по сценарию. В этой сессии обновлены только отчёты, прогонов не было.

## G34f3e3b8af10 и одиночные падения AddressAdd — 2026-12-03

В `pages/address_add_page.py` локаторы названия, ID и контактных полей привязаны к подписям. На STAGE «Доп. номер телефона» расположен раньше «E-mail», поэтому прежние позиционные XPath меняли местами эти поля. В `tests/test_address_add.py` и `tests/test_address_edit.py` при создании адреса ожидается модалка «Похожие адреса», если она появляется, и выбирается штатное «Продолжить создание». Перехват клика этой модалкой воспроизвёлся в ЛКЭ и ЛКЗ.

| Группа | nodeid | Итог полного прогона |
|---|---|---|
| G34f3e3b8af10 | `tests/test_address_add.py::test_address_add_lkz[lkz]` | FAIL / BLOCKED — поле второго добавочного отсутствует |
| G34f3e3b8af10 | `tests/test_address_edit.py::test_address_edit_lkz[lkz]` | FAIL / BLOCKED — поле второго добавочного отсутствует на шаге создания |
| Gcf3469344022 | `tests/test_address_add.py::test_address_add_lke[lke]` | FAIL / BLOCKED — прошёл модалку похожих адресов, поле второго добавочного отсутствует |
| G2b2544149782 | `tests/test_address_edit.py::test_address_edit_lke[lke]` | FAIL / BLOCKED — поле второго добавочного отсутствует на шаге создания |

Точные nodeid из таблицы переданы последовательно в `.venv\Scripts\python.exe` через `pytest.main` с параметрами `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no`. Обычный Chrome, `HEADLESS=false`, `USE_SELENOID=false`. JUnit первого прогона четырёх сценариев — `reports/address-20261203-address-tests.xml`, повтор обоих ЛКЗ после добавления обработки модалки — `reports/address-20261203-address-lkz-final.xml`. Соответствующие `*-locators.jsonl` показывают по одному видимому доступному полю на каждую подпись и 0 совпадений старого XPath второго добавочного после заполнения обоих телефонов. Всего по уникальным nodeid **0 PASS, 4 FAIL / BLOCKED, 0 NOT RUN**. Следующий шаг — подтвердить контракт второго добавочного, см. `ADDRESS-SECOND-EXTENSION` в KNOWN_ISSUES.

Отдельный контроль в ЛКЗ подтвердил создание адреса с доступными контактными полями, открытие его карточки из справочника и удаление контрольной записи. Сохранение изменений в карточке не подтверждено. Журналы — `reports/address-20261203-stage-control.log` и `reports/address-20261203-stage-control-record.log`.

Gfd8f6707b773 проверен по коду и отчёту. Сценарий `tests/test_filter_directory_lkz.py::test_address_directory_lkz[lkz]` падает в `filter_directory_page.Manual.second_save_filter` и не использует изменённые PageObject. NOT RUN.

## G054519fbc1ec — выбор адреса в задании, 2026-12-03

В `pages/address_list_page.py` кнопка выбора адреса определяется по «Сохранить» внутри модалки. Исходный позиционный XPath во всех четырёх случаях сначала находил скрытую кнопку регистрации. В `pages/shipment_task_page.py` OK привязан к диалогу «Задание успешно создано», показанному на STAGE после выбора адресов. Оба уточнённых XPath дали по одному видимому доступному совпадению в `reports/address-20261203-shipment-locators.log`. Для удаления задания аналогичный позиционный XPath уточнён по «Да».

Оба сценария редактирования после успешного создания задания остановились на подготовке грузоместа. Полный поиск «Софьи Ковалевской» на `/cargoPlaces/add` не вернул radio-элементов. В `pages/cargo_place_add_page.py` в полном сценарии ЛКЗ переиспользован выбор существующих тестовых адресов из `AddressesList`, с конкретными идентификаторами для отправления и доставки. Изменение проверено через сценарии, вызывающие `add_full_cargo_place_lkz`.

| Группа | nodeid | Итог |
|---|---|---|
| G054519fbc1ec | `tests/test_shipment_task_add.py::test_shipment_task_with_gm_add_lkz[lkz]` | PASS |
| G054519fbc1ec | `tests/test_shipment_task_add.py::test_shipment_task_without_gm_add_lkz[lkz]` | PASS |
| G054519fbc1ec | `tests/test_shipment_task_edit.py::test_shipment_task_with_gm_edit2_lkz[lkz]` | PASS в одиночном полном повторе |
| G054519fbc1ec | `tests/test_shipment_task_edit.py::test_shipment_task_with_gm_edit3_lkz[lkz]` | PASS |
| G23c3391a760a | `tests/test_shipment_task_operations.py::test_shipment_task_with_gm_delete_lkz[lkz]` | PASS |
| G9cd806dc8eac | `tests/test_cargo_place_add.py::test_cargo_place_add_lkz[lkz]` | PASS |
| G9cd806dc8eac | `tests/test_cargo_place_edit.py::test_cargo_place_edit_lkz[lkz]` | PASS |

Точные nodeid переданы последовательно в `.venv\Scripts\python.exe` через `pytest.main` с параметрами `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no`. Обычный Chrome, `HEADLESS=false`, `USE_SELENOID=false`. JUnit первого набора заданий — `reports/address-20261203-shipment.xml`, двух редактирований и двух сценариев грузомест — `reports/address-20261203-cargo.xml`. В последнем три PASS и ошибка setup `sidebar_button` в `edit2`. Первый запуск представителей в песочнице завершался падением Chrome при создании сессии, в обычном Chrome прогоны состоялись.

Одиночный повтор `edit2` с теми же параметрами — `reports/address-20261203-edit2-retry.xml` (**1 PASS**, без ошибок или пропусков). Финальный результат по уникальным nodeid данного раздела — **7 PASS, 0 FAIL, 0 NOT RUN**. Итог по двум запрошенным группам — **4 PASS, 2 FAIL / BLOCKED, 0 NOT RUN**.

## G34f3e3b8af10, Gcf3469344022, G2b2544149782 — уточнение контактных полей, 2026-12-03

Владелец подтвердил одинаковый контракт создания в ЛКЗ и ЛКЭ. В блоке есть один «Добавочный» и один «Доп. номер телефона». В `pages/address_add_page.py`, `tests/test_address_add.py` и `tests/test_address_edit.py` убраны шаги и локаторы для второго добавочного. Дополнительный телефон по-прежнему заполняется. Подтверждение удаления привязано к «Да» в диалоге, а для «Похожие адреса» используются штатные кнопки продолжения создания и редактирования.

Контактные поля редактирования ЛКЗ обнаружены на вкладке «Организация», с одним добавочным и одним дополнительным телефоном (`reports/address-20261203-contract-edit-tabs.jsonl`). Обновлены переход к контактам и локатор вкладки «Общая информация» для возврата после просмотра истории.

Точные nodeid прежней таблицы переданы последовательно в `.venv\Scripts\python.exe` через `pytest.main` с параметрами `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no`. Обычный Chrome, `HEADLESS=false`, `USE_SELENOID=false`. После устранения ожидания несуществующего поля первый JUnit `reports/address-20261203-contract-first.xml` показал четыре следующих отказа автоматизации: два подтверждения удаления и два перекрытия клика модалкой. В `reports/address-20261203-contract-second.xml` оба сценария создания и удаления прошли, а оба редактирования остановились на прежнем локаторе вкладки «Контакты».

| Группа | nodeid | Итог полного прогона |
|---|---|---|
| G34f3e3b8af10 | `tests/test_address_add.py::test_address_add_lkz[lkz]` | PASS |
| G34f3e3b8af10 | `tests/test_address_edit.py::test_address_edit_lkz[lkz]` | PASS |
| Gcf3469344022 | `tests/test_address_add.py::test_address_add_lke[lke]` | PASS |
| G2b2544149782 | `tests/test_address_edit.py::test_address_edit_lke[lke]` | PASS |

Итог **4 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Оба редактирования прошли до сохранения и проверки имени (`reports/address-20261203-contract-edit.xml`). Список полей редактирования по обоим кабинетам записан в `reports/address-20261203-contract-edit-contacts.jsonl`. После поиска тестового адреса перед изменением или удалением диагностическая обёртка проверяла маркер созданной записи в карточке. Проверки в самих сценариях сохранены.

## G10faddd4c4a8 — создание и прекращение страхового договора, 2026-12-03

В трёх baseline-отчётах прежний `confirm_button` находил сначала скрытую кнопку «Перейти к регистрации», затем видимый `OK`. В `pages/insurance_contract_add_page.py` кнопки `OK` привязаны к сообщениям об успешном создании и деактивации договора. После прохождения создания ЛКП отчёт показал кнопку «Да» в диалоге прекращения. Для неё выделен отдельный локатор, сохранены оба исходных ассерта. `pages/insurer_page.py` и `tests/test_insurance_add.py` открывают договор по точному номеру, введённому этим тестом, перед изменением записи.

Точные nodeid переданы последовательно в `.venv\Scripts\python.exe` через `pytest.main` с параметрами `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no --junitxml=reports/insurance-20261203-<прогон>.xml`. Обычный Chrome, `HEADLESS=false`, `USE_SELENOID=false`. Свежие JSON сохранялись отдельно от baseline. Запуск в песочнице остановился на создании сессии Chrome (`representative.xml`). Первый прогон ЛКЗ в обычном Chrome остановился в setup (`lkz-first.xml`). В `roles.xml` ЛКП дошёл до диалога прекращения и завершился FAIL на кнопке подтверждения, ЛКЭ и ЛКЗ — ERROR в setup. Договор ЛКП из попытки с FAIL был создан, подтверждение его деактивации отсутствует.

| nodeid | Контроль после правок (`final.xml`) |
|---|---|
| `tests/test_insurance_add.py::test_insurance_contract_add_lke[lke]` | PASS, включая создание, деактивацию и teardown |
| `tests/test_insurance_add.py::test_insurance_contract_add_lkp[lkp]` | ERROR в setup, ожидание `sidebar_button` |
| `tests/test_insurance_add.py::test_insurance_contract_add_lkz[lkz]` | ERROR в setup, ожидание `sidebar_button` |

В ЛКЭ локаторы обоих `OK`, номера договора и кнопки «Да» дали по одному видимому доступному совпадению (`reports/insurance-20261203-final-locators.jsonl`).

Одиночных падений, вызывающих `InsuranceAdd`, кроме трёх nodeid группы, в baseline и коде не найдено. Gcc9b223d1c9d проверен по коду и отчёту, относится к привязке договора в `Contractor` и имеет статус NOT RUN. Gb25846ecf39c и G0d730f89c43b относятся к фильтрации застрахованных рейсов, падают в `SideBar` и имеют статус NOT RUN. Других действующих вызовов изменённых локаторов нет. Создание заявок и связанные сложные сценарии перенесены в заключительный этап `PLAN.md`.

Повтор ЛКП и ЛКЗ с той же версией кода и диагностикой ответов входа при ошибке завершился **2 PASS** за 41,81 с (`reports/insurance-20261203-auth-recheck.xml`). Оба теста прошли до teardown. Четыре изменённых локатора в каждой роли дали по одному видимому доступному совпадению (`reports/insurance-20261203-auth-recheck-locators.jsonl`). Сбой входа в этом повторе не воспроизвёлся.

Финальный результат по уникальным nodeid группы — **3 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Причина периодических ошибок setup остаётся открытой, см. KNOWN_ISSUES. Создание заявок отложено по PLAN.

## Gd26477df7592 и связанные одиночные падения — 2026-12-03

В baseline обоих сценариев создания старый XPath находил скрытую кнопку «Перейти к регистрации» первой и видимый доступный `OK` вторым. В `pages/group_page.py` кнопка `OK` привязана к диалогу «Группа успешно создана». Проверка сообщения о создании сохранена. В обоих прогонах новый локатор дал одно видимое доступное совпадение.

| Группа | nodeid | Итог полного прогона |
|---|---|---|
| Gd26477df7592 | `tests/test_group_lke.py::test_group_attr_add_lke[lke]` | PASS, `reports/group-20261203-attr-chrome.xml` |
| Gd26477df7592 | `tests/test_group_lke.py::test_group_client_add_lke[lke]` | PASS, `reports/group-20261203-client.xml` |
| G2ab398025c5d | `tests/test_group_lke.py::test_group_delete_lke[lke]` | FAIL / BLOCKED — обе попытки дошли до списка после создания, ожидание `groups_delete_button` истекло |
| G993c39f123da | `tests/test_user_operations_lke.py::test_user_group_lke[lke]` | NOT RUN в этой сессии. Использует `user_add_page.User`. Исторический PASS (FLAKY_EDO) уже отмечен выше |

Точные nodeid создания и удаления запускались по одному в `.venv/Scripts/python.exe` через `pytest.main` с `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no --junitxml=reports/group-20261203-<прогон>.xml`. Обычный Chrome, `HEADLESS=false`, `USE_SELENOID=false`. В первом запуске представителя в песочнице Chrome завершился при создании сессии (`group-20261203-attr.xml`). Оба итоговых PASS получены от setup до teardown в Chrome вне песочницы, без ошибок и пропусков. Файлы `group-20261203-{attr-chrome,client}.jsonl` содержат проверку локатора.

G2ab398025c5d исходно падал в `profile_page.Profile` на подтверждении «Да», где XPath также сначала находил кнопку регистрации. В `tests/test_group_lke.py` сценарий теперь создаёт группу с уникальным именем. В `pages/profile_page.py` удаление привязано к этой записи и отдельному подтверждению «Да». В двух полных попытках, `reports/group-20261203-delete.xml` и `reports/group-20261203-delete-final.xml`, корзина не стала доступной до истечения ожидания. Клик по «Да» и исчезновение строки не подтверждены. Две созданные в попытках группы остались без подтверждённого удаления. Следующий шаг указан в `KNOWN_ISSUES.md` под G2ab398025c5d.

Сверка с 178 уникальными nodeid из `repair/baseline/20261201-131550/failures` подтвердила ровно по одной записи для двух PASS. Оба впервые отражены в PROGRESS, поэтому прирост составляет **2 уникальных восстановленных nodeid**. G2ab398025c5d и исторический результат G993c39f123da в этот прирост не включены. В batches других одиночных падений с PageObject `group_page.Group` нет.

## G4b12847c2ed5 и G14f2ecdf0a0b — пользовательские поля ЛКЭ, 2026-12-03

Во всех трёх baseline-отчётах позиционный XPath `click_ok` находил скрытую кнопку «Перейти к регистрации», при этом digest содержал видимый `OK`. В `pages/custom_field_param_page.py` локатор привязан к кнопке `OK` в диалоге Ant Design. В первом прогоне после правки STAGE вернул ошибку уникальности латинского имени `new field`. Попытка с латинским суффиксом в кириллическом имени показала ошибку валидации этого поля. В `tests/test_settings_custom_lke.py` имена теперь уникальные, суффиксы формируются на соответствующих алфавитах, текст «Поле успешно создано» проверяется перед закрытием диалога с явным ожиданием.

Редактирование создаёт своё поле. В основной таблице иконка редактирования скрыта, а в закреплённой правой колонке по тому же `data-row-key` доступна видимая копия. Тест выбирает её по имени созданного поля и ключу строки, сверяет латинское имя перед редактированием и проверяет новое имя в списке после сохранения. Структура таблицы подтверждена отдельно в `reports/custom-field-20261203/table-structure.json`.

| Группа | nodeid | Итог полного прогона и JUnit |
|---|---|---|
| G4b12847c2ed5 | `tests/test_settings_custom_lke.py::test_create_custom_field_lke[lke]` | PASS, `names-representative.xml` |
| G4b12847c2ed5 | `tests/test_settings_custom_lke.py::test_create_custom_field2_lke[lke]` | PASS, `remaining.xml` |
| G14f2ecdf0a0b | `tests/test_settings_custom_lke.py::test_edit_custom_field_lke[lke]` | PASS, `edit-fixed-column.xml` |

Точные nodeid из таблицы последовательно передавались в `.venv/Scripts/python.exe reports/custom-field-20261203/run.py <имя-прогона> <nodeid...>`. Обёртка запускала pytest с `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no --junitxml=reports/custom-field-20261203/<имя-прогона>.xml` и сохраняла новые JSON отдельно. Обычный локальный Chrome с `HEADLESS=false` и `USE_SELENOID=false`. В первом запуске в песочнице Chrome завершился при создании сессии, в `remaining.xml` предыдущая версия редактирования остановилась на скрытой иконке. В итоговых прогонах у каждого `OK` было одно видимое доступное совпадение. Все три PASS получены от setup до teardown.

Сверка с `repair/baseline/20261201-131550/failures` подтвердила по одной записи для каждого из трёх nodeid среди 178 уникальных. Все три впервые появляются в PROGRESS. Прирост **3 уникальных восстановленных nodeid**, итог по цели **3 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Других одиночных падений с тем же PageObject в batches нет. G62b9a4cd0f12 вызывает этот PageObject позже, после исходного падения в `setting_page.Settings.edit_field`. Gccc2c0e692fa и G46faa8ea3344 относятся к удалению в `setting_page.Settings`, а Gf5800683973a — к отдельному PageObject `custom_page.CustomFieldParam` в ЛКП. Эти соседние сценарии не запускались и в прирост не входят. Следующий шаг для G62b9a4cd0f12 указан в KNOWN_ISSUES.

## Gf10fad2f7afb — подтверждение обновления профиля ЛКЗ и ЛКП, 2026-12-03

В двух исходных отчётах общий XPath сначала находил скрытую кнопку регистрации, затем видимую и доступную `OK`. В `pages/profile_page.py` локатор `confirm_button` ограничен кнопкой `OK` в диалоге «Профиль успешно обновлен». Точная проверка сообщения при сохранении сохранена.

| nodeid | Итог полного прогона и JUnit |
|---|---|
| `tests/test_profile_edit.py::test_profile_edit_lkz[lkz]` | PASS, `reports/profile-20261203-lkz.xml` |
| `tests/test_profile_edit.py::test_profile_edit_lkp[lkp]` | PASS, `reports/profile-20261203/initial.xml` |

ЛКЗ запущен через `./.venv/Scripts/python.exe -m pytest`, остальные сценарии переданы точными nodeid в `./.venv/Scripts/python.exe reports/profile-20261203/run.py initial <nodeid...>`. Параметры pytest в обоих случаях `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no --junitxml=<отчёт>`. Обычный локальный Chrome, `HEADLESS=false`, `USE_SELENOID=false`. Для каждого из четырёх подтверждений в ЛКП диагностика зафиксировала одно видимое и доступное совпадение. Оба nodeid впервые подтверждены в PROGRESS и представлены в baseline ровно одним отчётом каждый.

## Gd2c7241965bb — сохранение профиля ЛКЭ, 2026-12-03

| nodeid | Итог |
|---|---|
| `tests/test_profile_edit.py::test_profile_check_lke[lke]` | FAIL / BLOCKED |
| `tests/test_profile_edit.py::test_profile_edit_lke[lke]` | FAIL / BLOCKED |

Каждый сценарий выполнен дважды до завершения pytest с teardown. Отчёты `reports/profile-20261203/initial.xml` и `reports/profile-20261203/lke-diagnostics.xml`. Во втором запуске обёртка получила `lke-diagnostics` и точные nodeid с теми же параметрами pytest. Оба сценария остановились на первой проверке сообщения об успешном сохранении. Диагностика зафиксировала «Исправьте ошибки в форме», запрос сохранения не наблюдался. В форме подсвечены пустые номер и дата записи в реестре уведомлений о транспортно-экспедиционной деятельности. Для продолжения нужны подтверждённые тестовые реквизиты реестра или подготовленный профиль ЛКЭ. Оба nodeid есть в baseline по одному разу, прирост по группе **0**.

## G2ab398025c5d — удаление группы ЛКЭ, повторная проверка, 2026-12-03

В `initial.xml` сценарий создал группу и остановился на корзине. Диагностика сразу после попытки нашла строку по точному имени в основной таблице с ключом `data-row-key` и скрытой иконкой. В `pages/profile_page.py` корзина теперь ищется в закреплённой правой колонке по ключу строки с точным именем. В повторном прогоне оба локатора, корзины и «Да», дали по одному видимому доступному совпадению. После подтверждения строка исчезла.

`tests/test_group_lke.py::test_group_delete_lke[lke]` — **PASS**, `reports/profile-20261203/lke-diagnostics.xml`. Запущен последовательно с двумя сценариями ЛКЭ через ту же обёртку и параметры pytest. Это единственное одиночное падение `profile_page.Profile` в batches. В предыдущем разделе nodeid числился заблокированным. PASS для него учтён впервые.

Из 178 уникальных nodeid baseline каждый из пяти целевых найден ровно один раз. Итог **3 PASS, 2 FAIL / BLOCKED, 0 NOT RUN**. Прирост **3 уникальных восстановленных nodeid**, включая удаление группы.

Связанные проверки создания `tests/test_group_lke.py::test_group_attr_add_lke[lke]` и `tests/test_group_lke.py::test_group_client_add_lke[lke]` повторены последовательно той же обёрткой с именем прогона `group-create-regression`. Оба сценария прошли полностью, JUnit `reports/profile-20261203/group-create-regression.xml`. Эти два ранее учтённых PASS не увеличивают прирост.

## Gd2c7241965bb — обязательные поля реестра ЛКЭ, повторная проверка, 2026-12-03

Пользователь подтвердил обязательность обоих полей, допустимость букв и цифр в номере и требование даты в прошлом. В `pages/profile_page.py` добавлены локаторы и заполнение полей через календарь. Оба сценария в `tests/test_profile_edit.py` вводят номер с префиксом `AUTO` и дату семью днями раньше запуска. Первый прогон `registry-check.xml` показал, что при вводе с точками календарь выбрал текущий день, а STAGE отклонил запрос с HTTP 400. В итоговой реализации вводятся цифры без разделителей и проверяется выбранная дата. После перезагрузки сценарий проверки профиля сверяет почтовый адрес, номер и дату по значениям соответствующих полей.

| nodeid | Итог полного прогона и JUnit |
|---|---|
| `tests/test_profile_edit.py::test_profile_check_lke[lke]` | PASS, `reports/profile-20261203/registry-final.xml` и контрольный `reports/profile-20261203/registry-persistence.xml` |
| `tests/test_profile_edit.py::test_profile_edit_lke[lke]` | PASS, `reports/profile-20261203/registry-final.xml` |

Точные nodeid последовательно переданы в `./.venv/Scripts/python.exe reports/profile-20261203/run.py registry-final <nodeid...>` и `./.venv/Scripts/python.exe reports/profile-20261203/run.py registry-persistence "tests/test_profile_edit.py::test_profile_check_lke[lke]"`. Pytest запущен с `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no --junitxml=<отчёт>` в обычном локальном Chrome. Итог по группе **2 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Оба nodeid найдены по одному разу среди 178 уникальных падений baseline и ранее числились заблокированными. Прирост **2 уникальных nodeid**. Контрольный повтор не увеличивает счётчик. Суммарно по трём группам Profile восстановлено **5 уникальных nodeid**.
## Фильтры справочников ЛКЭ, ЛКП и ЛКЗ — 2026-12-03

Первый последовательный прогон всех восьми nodeid на STAGE завершился восемью FAIL, `reports/directory-20261203/initial.xml`. После выбора фильтра таблица могла сохранять предыдущую выдачу. Проверки отдельных старых записей зависели от первой страницы в 100 строк. Точечный поиск подтвердил принадлежность записей к ожидаемым статусам для водителей и типу перевозки для полуприцепов ЛКЭ. Отдельно выявлены изменения данных и позиционный локатор пункта «Автовоз» в ЛКП.

В `pages/filter_directory_page.py` добавлены ожидания непустой таблицы с нужным значением в указанной колонке и пустой выдачи без строк. Локатор «Автовоз» использует название опции. В `tests/test_filter_directory_lke.py`, `tests/test_filter_directory_lkp.py` и `tests/test_filter_directory_lkz.py` проверки подтверждают состояние строк и при необходимости ищут известную запись точечно. Тариф ЛКП `ПБ-20251224202829` виден только среди неактивных. В активных подтверждён `ПЧ-20250705130434`. Тариф ЛКЗ `ГГ-20250705130741` виден под активным статусом и исчезает при выборе неактивного. У ТС ЛКП `ТС20240116131611` статус «Эксплуатация приостановлена». Отрицательный контроль для приостановленных ТС использует запись, подтверждённую на шаге «На заказе». Тягач `ВТЯГ-20240421205938` найден среди приостановленных и исключён из «Нет заказов». Для положительного контроля этого статуса подтверждён `WAHATRACK`.

| Группа | nodeid | Итог полного прогона и JUnit в `reports/directory-20261203/` |
|---|---|---|
| G8bb6fb2ba59e | `tests/test_filter_directory_lke.py::test_drivers_directory_lke[lke]` | PASS, `lke-final.xml` |
| Gd27f54274a48 | `tests/test_filter_directory_lke.py::test_tractors_directory_lke[lke]` | PASS, `lke-catalog-control.xml` |
| G1227cc16a61e | `tests/test_filter_directory_lke.py::test_trailer_directory_lke[lke]` | PASS, `lke-catalog-control.xml` |
| G5be587332b19 | `tests/test_filter_directory_lkp.py::test_driver_directory_lkp[lkp]` | PASS, `lkp-driver-control.xml` |
| G7174fb376b7c | `tests/test_filter_directory_lkp.py::test_tariff_directory_lkp[lkp]` | PASS, `lke-lkz-control.xml` |
| G090b1149821f | `tests/test_filter_directory_lkp.py::test_trailer_directory_lkp[lkp]` | FAIL / BLOCKED, `lkp-final.xml`. Пункты «Автовоз» и «Контейнеровоз» пройдены. В «Назначен на заказ» нет активного тестового полуприцепа, ожидаемая запись перешла в «Нет заказов». |
| Gabcfd2aeb241 | `tests/test_filter_directory_lkp.py::test_vehicle_directory_lkp[lkp]` | PASS, `lkp-final.xml` |
| Gee68633b07ac | `tests/test_filter_directory_lkz.py::test_tariff_directory_lkz[lkz]` | PASS, `lke-lkz-control.xml` |

Точные nodeid запускались последовательно в обычном локальном Chrome через `./.venv/Scripts/python.exe reports/directory-20261203/run.py <имя-прогона> <nodeid...>`. Параметры pytest `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no --junitxml=<отчёт>`. `HEADLESS=false`, `USE_SELENOID=false`. Свежие JSON сохранены отдельно от baseline. Каждому из восьми целевых nodeid соответствует один отчёт среди 178 уникальных падений baseline. До этого раздела ни один из восьми nodeid не упоминался в PROGRESS.

Итог по цели — **7 PASS, 1 FAIL / BLOCKED, 0 NOT RUN**. Прирост **7 уникальных восстановленных nodeid**. Ошибка setup при открытии меню тягачей ЛКЭ в `lke-lkz-control.xml` не воспроизвелась в полном контроле `lke-catalog-control.xml`. Для оставшегося сценария нужны тестовые полуприцепы в двух заказных статусах. См. KNOWN_ISSUES.

## G090b1149821f — повтор после подготовки данных ЛКП, 2026-12-03

В `lkp-final.xml` тест `tests/test_filter_directory_lkp.py::test_trailer_directory_lkp[lkp]` упал на проверке наличия `СЛОТОВ_ПРИЦЕП` после выбора «Назначен на заказ». Запись находилась в статусе «Нет заказов». После подготовки данных в ЛКП подтверждены две активные записи. `ПП-20260729150822` имеет статус «Назначен на заказ», `ПП-20261126001040` — «На заказе» (`reports/directory-20261203/probe-lkp-added.jsonl`).

В `tests/test_filter_directory_lkp.py` оба шага ожидают строки с выбранным статусом и указанной записью. Каждый шаг исключает запись с другим заказным статусом и сохраняет прежний отрицательный контроль.

Команда `./.venv/Scripts/python.exe reports/directory-20261203/run.py lkp-trailer-added 'tests/test_filter_directory_lkp.py::test_trailer_directory_lkp[lkp]'` выполнила сценарий целиком на STAGE в обычном Chrome с указанными выше параметрами pytest. JUnit `reports/directory-20261203/lkp-trailer-added.xml` — **1 PASS за 102,75 с**, без rerun или skip. Один отчёт для этого nodeid в baseline, ранее подтверждённых PASS для него не было. Прирост **1 уникальный nodeid**. Итог по восьми группам — **8 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Блокер закрыт.


## Gbc6dc1b28407 — подтверждение удаления тарифов, 2026-12-03

Во всех трёх baseline-отчётах прежний XPath сначала находил скрытую кнопку «Перейти к регистрации», затем видимую и доступную «Да». В `pages/tariff_ftl_add_page.py` кнопка «Да» привязана к диалогу «Подтвердите действие», а кнопка `OK` — к сообщению «Тариф успешно удален». Проверка этого сообщения сохранена. `pages/tariffs_list_page.py` ищет ссылку по точному имени. Три сценария в `tests/test_tariff_edit_lke.py`, `tests/test_tariff_edit_lkp.py` и `tests/test_tariff_edit_lkz.py` создают собственный тариф с уникальным именем и удаляют его. Для подготовки данных используют существующие шаги создания ПЧ, ПРР и ПБ, вынесенные из `tests/test_tariff_ftl_add_lke.py`, `tests/test_tariff_luo_add_lkp.py` и `tests/test_tariff_ftl_add_lkz.py` в `helpers/tariff_setup.py`.

| nodeid | Итог полного прогона и JUnit в `reports/tariff-delete-20261203/` |
|---|---|
| `tests/test_tariff_edit_lke.py::test_tariff_delete_lke[lke]` | PASS, `lke-local.xml` |
| `tests/test_tariff_edit_lkp.py::test_tariff_delete_lkp[lkp]` | PASS, `batch.xml` |
| `tests/test_tariff_edit_lkz.py::test_tariff_delete_lkz[lkz]` | PASS, `batch.xml` |
| `tests/test_tariff_ftl_add_lke.py::test_ftl_hh_tariff_add_lke[lke]` | PASS, контроль в `batch.xml` |
| `tests/test_tariff_luo_add_lkp.py::test_luo_tariff_add_lkp[lkp]` | PASS, контроль в `batch.xml` |
| `tests/test_tariff_ftl_add_lkz.py::test_ftl_ml_tariff_add_lkz[lkz]` | PASS, контроль в `batch.xml` |

Точные nodeid из таблицы последовательно переданы в `./.venv/Scripts/python.exe reports/tariff-delete-20261203/run.py lke-local <nodeid>` для представителя и `./.venv/Scripts/python.exe reports/tariff-delete-20261203/run.py batch <nodeid...>` для остальных пяти. Параметры pytest `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no --junitxml=<отчёт>`, обычный локальный Chrome с `HEADLESS=false` и `USE_SELENOID=false`. Первая попытка представителя внутри песочницы завершилась ошибкой setup `SessionNotCreatedException` до доступа к STAGE (`representative.xml`). Повтор вне песочницы прошёл полностью.

Итог по группе **3 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Для каждого из трёх восстановленных nodeid найден один исходный отчёт среди 178 baseline JSON, с точным совпадением поля `nodeid`. В предыдущих записях PROGRESS этих трёх nodeid не было. Прирост **3 уникальных nodeid**. Три контрольных PASS уже учитывались ранее.

### Связанное одиночное падение G236056ba3c54

`tests/test_tariff_edit_lke.py::test_ftl_ml_tariff_copy_lke[lke]` — **NOT RUN**. Это единственный одиночный отчёт для `tariff_ftl_add_page.FTLTariffAdd`. В baseline поле `extra_mileage_input` отсутствует, а форма копирования показывает конфигурацию «По весу ГМ» и поля сборов ГМ. При возобновлении копирования проверить, какой тип тарифа выбирает фильтр «ПБ», и привязать сценарий к собственному тарифу «Пробег». Сценарии копирования не запускались. См. KNOWN_ISSUES.

## Gfd8f6707b773 — сохранение фильтров адресного справочника ЛКЗ, 2026-12-03

`tests/test_filter_directory_lkz.py::test_address_directory_lkz[lkz]` — **PASS**, полный прогон на STAGE (com), 139,31 с. Baseline: `Manual.second_save_filter` находил две кнопки, первой была скрытая «Перейти к регистрации», второй — видимая submit-кнопка «Сохранить». В `pages/filter_directory_page.py` локатор привязан к диалогу «Сохранить фильтр» и его submit-кнопке «Сохранить». Оба вызова локатора находятся в этом сценарии. В полном прогоне выполнены сохранение обоих фильтров, проверки их применения, переименование, удаление и teardown.

Команда: `./.venv/Scripts/python.exe reports/directory-20261203/run.py address-lkz-gfd8f6707b773-1 'tests/test_filter_directory_lkz.py::test_address_directory_lkz[lkz]'`. Параметры запуска: `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no`, обычный локальный Chrome. JUnit: [address-lkz-gfd8f6707b773-1.xml](../reports/directory-20261203/address-lkz-gfd8f6707b773-1.xml).

Итог по группе — **1 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Прирост — один ранее не подтверждённый baseline nodeid. Работа по группе завершена. Следующая по PLAN группа — G62b9a4cd0f12.

## G62b9a4cd0f12 — редактирование поля ЛКЭ со списком значений, 2026-12-03

`tests/test_settings_custom_lke.py::test_edit_custom_field2_lke[lke]` — **PASS**, полный прогон на STAGE (com), 19,55 с. Baseline: позиционный `edit_field` находил одну скрытую иконку. Тест создаёт уникальное поле существующим методом, открывает его по имени и ключу строки в закреплённой колонке через `pages/setting_page.py` и сверяет латинское имя. В первом прогоне открылась форма добавления значения, но старый `confirm_add` не нашёл доступную кнопку. В `pages/custom_field_param_page.py` кнопка «Сохранить» привязана к диалогу с полями значения. Тест в `tests/test_settings_custom_lke.py` проверяет строку с номером и названием значения перед сохранением поля и новое имя в списке после сохранения.

Команда: `./.venv/Scripts/python.exe reports/custom-field-20261203/run.py edit-values-3 'tests/test_settings_custom_lke.py::test_edit_custom_field2_lke[lke]'`. Параметры pytest: `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no`, обычный локальный Chrome. JUnit: `reports/custom-field-20261203/edit-values-3.xml`. Промежуточные отчёты: `edit-values-1.xml` — FAIL на сохранении значения, `edit-values-2.xml` — ERROR на ожидании `sidebar_button` в setup. Повтор прошёл от setup до teardown. Прирост — один ранее не подтверждённый baseline nodeid. Следующий шаг — контроль ранее восстановленных сценариев CustomFieldParam.

## G46faa8ea3344 — удаление пользовательского поля ЛКЭ, 2026-12-03

`tests/test_settings_custom_lke.py::test_delete_custom_field_lke[lke]` — **PASS**, полный прогон на STAGE (com), 17,77 с. В baseline широкий `delete_ok` находил скрытую кнопку регистрации первой и видимую «Да» второй. Сценарий в `tests/test_settings_custom_lke.py` теперь создаёт собственное поле «Заявка» / «Ввод нескольких значений», как у записи на исходном скриншоте. `pages/setting_page.py` открывает корзину в закреплённой колонке по ключу строки, подтверждает «Да» в диалоге «Подтвердить действие» и ждёт исчезновения своей записи.

Команда: `./.venv/Scripts/python.exe reports/custom-field-20261203/run.py deletion-1 'tests/test_settings_custom_lke.py::test_delete_custom_field_lke[lke]'` с теми же параметрами pytest и Chrome. JUnit: `reports/custom-field-20261203/deletion-1.xml`. Прирост — один ранее не подтверждённый baseline nodeid. Следующий шаг — второй сценарий удаления.

## Gccc2c0e692fa — второе удаление пользовательского поля ЛКЭ, 2026-12-03

`tests/test_settings_custom_lke.py::test_delete_custom_field2_lke[lke]` — **PASS**, полный прогон на STAGE (com), 17,83 с. В baseline у `delete_ok` было одно скрытое совпадение, «Перейти к регистрации». Диалог удаления не подтверждался. Сценарий в `tests/test_settings_custom_lke.py` теперь создаёт собственное поле «Контрагент» / «Текстовое значение» через существующий метод и использует тот же метод удаления из `pages/setting_page.py`. В прогоне подтверждены открытие диалога, клик «Да» и исчезновение созданной записи.

Команда: `./.venv/Scripts/python.exe reports/custom-field-20261203/run.py deletion-2 'tests/test_settings_custom_lke.py::test_delete_custom_field2_lke[lke]'` с теми же параметрами pytest и Chrome. JUnit: `reports/custom-field-20261203/deletion-2.xml`. Прирост — один ранее не подтверждённый baseline nodeid. Следующий шаг — контроль ранее восстановленных сценариев CustomFieldParam.

По трём целевым группам **3 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Для каждого целевого nodeid в baseline найден ровно один исходный отчёт. Прирост — **3 уникальных восстановленных nodeid**.

Связанный контроль — **3 PASS** за 50,06 с, `reports/custom-field-20261203/edit-delete-control.xml`. Команда: `./.venv/Scripts/python.exe reports/custom-field-20261203/run.py edit-delete-control 'tests/test_settings_custom_lke.py::test_create_custom_field_lke[lke]' 'tests/test_settings_custom_lke.py::test_edit_custom_field_lke[lke]' 'tests/test_settings_custom_lke.py::test_create_custom_field2_lke[lke]'`. Контрольные nodeid уже учтены в предыдущих итогах. Все три целевые группы закрыты.

## Gb8c358bf3035 и G57d8dea830b1 — настройки уведомлений, 2026-12-03

| Группа | Nodeid | Итог на STAGE (com) |
|---|---|---|
| Gb8c358bf3035 | `tests/test_notifications_lkp.py::test_notification_field_lkp[lkp]` | **PASS**, 113,910 с |
| G57d8dea830b1 | `tests/test_notifications_lkz.py::test_notification_field_lkz[lkz]` | **PASS**, 121,281 с |

В обоих baseline-отчётах селект перекрывала нижняя панель `settings-form__actions`. Прокрутка к центру перед обычным кликом подтвердила исправление в полном прогоне ЛКП (`lkp-2.xml`). При переходе на поиск по открытому меню предыдущее меню успевало перекрыть следующее (`final-1.xml`). Добавлено ожидание закрытия предыдущего меню.

Изменены `pages/notifications_page.py`, `tests/test_notifications_lkp.py` и `tests/test_notifications_lkz.py`. Именованные опции подтверждены в открытых списках по точному тексту. В обеих ролях проверены сохранение настроек и сброс 21 настройки СМС после перезагрузки. В ЛКЗ дополнительно проверены два последовательных сохранения режима СМС, «Только по рабочим дням» и «Никогда». Для шагов с клавиатурой сохранена последовательность нажатий и проверено сохранение выбранных значений.

Команда в локальном Chrome при `USE_SELENOID=false` и `HEADLESS=false`:

```powershell
./.venv/Scripts/python.exe -m pytest 'tests/test_notifications_lkp.py::test_notification_field_lkp[lkp]' 'tests/test_notifications_lkz.py::test_notification_field_lkz[lkz]' --domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no --junitxml=reports/notifications-20261203/final-2.xml
```

[Итоговый JUnit](../reports/notifications-20261203/final-2.xml) подтвердил **2 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Оба сценария прошли от setup до teardown. Прирост — два уникальных baseline nodeid. `lkp-1.xml` относится к отдельной ошибке старта Chrome в песочнице. Следующий шаг по этим группам не требуется.

## G35e83da40fed — создание водителя с подписью директора в ЛКП, 2026-12-03

`tests/test_driver_add_lkp.py::test_driver3_add_lkp[lkp]` — **PASS**, полный прогон на STAGE (com), 54,25 с. Baseline на `/drivers/create` показывает выбранное «Из подписи (директор)» и 0 совпадений для `attorney_date`. В `tests/test_driver_add_lkp.py` сценарий сохраняет выбор подписи директора, проверяет недоступность даты и номера доверенности и переходит к созданию. В полном прогоне выполнены проверки профиля, назначение и снятие ТС, приостановка, возобновление и подтверждение увольнения.

Команда: `./.venv/Scripts/python.exe reports/driver-20261203/run.py director-2 'tests/test_driver_add_lkp.py::test_driver3_add_lkp[lkp]'`. Параметры pytest: `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no`. [JUnit](../reports/driver-20261203/director-2.xml). Первая попытка `director-1.xml` остановилась в setup из-за сбоя Chrome в песочнице. Итоговый прогон выполнен в обычном локальном Chrome.

Среди 178 уникальных nodeid baseline у создания и редактирования водителей только один отчёт, для указанного nodeid. Других необработанных baseline-падений в `test_driver_add_*` и `test_driver_edit_*` нет. Сценарий с бумажной доверенностью использует поля доверенности после выбора своей опции. Сценарий ЛКЭ с подписью директора эти поля пропускает, а редактирование ЛКП создаёт водителя через `add_base_driver` без этого блока. В PROGRESS целевой PASS подтверждён впервые. Итог по группе **1 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Прирост **1 уникальный baseline nodeid**.

Последовательные контроли на STAGE (**3 PASS**) с теми же параметрами pytest и Chrome:

- `tests/test_driver_add_lkp.py::test_driver2_add_lkp[lkp]` — бумажная доверенность, включая ввод даты и номера.
- `tests/test_driver_add_lke.py::test_own_driver2_add_lke[lke]` — подпись директора.
- `tests/test_driver_edit_lkp.py::test_driver_edit_1_own_lkp[lkp]` — редактирование созданного водителя.

Команда: `./.venv/Scripts/python.exe reports/driver-20261203/run.py controls 'tests/test_driver_add_lkp.py::test_driver2_add_lkp[lkp]' 'tests/test_driver_add_lke.py::test_own_driver2_add_lke[lke]' 'tests/test_driver_edit_lkp.py::test_driver_edit_1_own_lkp[lkp]'`. [JUnit](../reports/driver-20261203/controls.xml). Ни один контрольный nodeid не входит в baseline. Работа по группе завершена.

## Gf5800683973a — создание пользовательского поля ЛКП, 2026-12-03

`tests/test_settings_custom_lkp.py::test_create_custom_field_lkp[lkp]` — **PASS**, полный прогон на STAGE (com), 20,44 с. В baseline третий `ant-btn-primary` оказался скрытой кнопкой регистрации. В `tests/test_settings_custom_lkp.py` переиспользован проверенный в ЛКЭ Page Object: «Сохранить» привязана к диалогу добавления значения. В тесте проверяются две добавленные строки значений и точное имя созданного поля после перезагрузки.

Команда: `./.venv/Scripts/python.exe reports/custom-field-20261203/run.py lkp-create-1 'tests/test_settings_custom_lkp.py::test_create_custom_field_lkp[lkp]'`. Параметры pytest: `--domain=com -q --tb=short -o addopts= --reruns 0 --show-capture=no`. [JUnit](../reports/custom-field-20261203/lkp-create-1.xml).

В baseline одна запись для nodeid. Прежних подтверждённых PASS нет. Прирост **1 уникальный baseline nodeid**. Следующий шаг — последовательные прогоны редактирования и удаления ЛКП.

## G50008f6a069a, G4628eddaa0af и Gf4a972e76dfa — редактирование и удаление полей ЛКП, 2026-12-03

| Группа | Nodeid | Итог на STAGE (com) |
|---|---|---|
| G50008f6a069a | `tests/test_settings_custom_lkp.py::test_edit_custom_field_lkp[lkp]` | **PASS**, 39,728 с |
| G4628eddaa0af | `tests/test_settings_custom_lkp.py::test_delete_custom_field_lkp[lkp]` | **PASS**, 19,294 с |
| Gf4a972e76dfa | `tests/test_settings_custom_lkp.py::test_delete_custom_field2_lkp[lkp]` | **PASS**, полный одиночный повтор, 35,36 с |

В baseline в обоих позиционных локаторах второй иконки было 0 совпадений. Широкий `delete_ok` совпал со скрытой кнопкой регистрации и видимой «Да». В `tests/test_settings_custom_lkp.py` каждый сценарий создаёт собственное поле с уникальным именем. Переиспользованы выбор действия по ключу строки в закреплённой колонке и подтверждение удаления в диалоге. Точное имя проверяется после перезагрузки. В первом запуске второе удаление остановилось в `base_fixture` по таймауту `sidebar_button`, до тестовых операций. Полный одиночный повтор прошёл.

Команды с параметрами pytest из записи Gf5800683973a:

~~~powershell
./.venv/Scripts/python.exe reports/custom-field-20261203/run.py lkp-targets-1 'tests/test_settings_custom_lkp.py::test_edit_custom_field_lkp[lkp]' 'tests/test_settings_custom_lkp.py::test_delete_custom_field_lkp[lkp]' 'tests/test_settings_custom_lkp.py::test_delete_custom_field2_lkp[lkp]'
./.venv/Scripts/python.exe reports/custom-field-20261203/run.py lkp-delete2-recheck 'tests/test_settings_custom_lkp.py::test_delete_custom_field2_lkp[lkp]'
~~~

[JUnit серии](../reports/custom-field-20261203/lkp-targets-1.xml) и [JUnit повтора](../reports/custom-field-20261203/lkp-delete2-recheck.xml).

У каждого из четырёх целевых nodeid ровно одна запись в baseline из 178 уникальных nodeid. До этой задачи у них не было подтверждённых PASS в PROGRESS и сохранённых JUnit. Повтор удаления учтён один раз. Итог по цели **4 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Прирост **4 уникальных baseline nodeid**, с 101 до 105 по срезу PLAN.

Связанные контроли ЛКП вне baseline:

- `tests/test_settings_custom_lkp.py::test_edit_custom_field2_lkp[lkp]` — **PASS**, полный повтор с проверкой изменения поля «Договор» на «Контрагент».
- `tests/test_settings_custom_lkp.py::test_create_custom_field2_lkp[lkp]` — **BLOCKED**. В первом запуске pytest выдал ERROR в setup по `sidebar_button`, в повторе — ERROR по `user_email_input`. Тело теста не выполнялось. Следующий шаг — диагностировать нестабильный вход в отдельной задаче и повторить этот контроль.

Команда для обеих попыток: `./.venv/Scripts/python.exe reports/custom-field-20261203/run.py lkp-controls-1 'tests/test_settings_custom_lkp.py::test_create_custom_field2_lkp[lkp]' 'tests/test_settings_custom_lkp.py::test_edit_custom_field2_lkp[lkp]'`. Для повтора использовано имя отчёта `lkp-controls-2`. [Первая серия](../reports/custom-field-20261203/lkp-controls-1.xml), [повтор](../reports/custom-field-20261203/lkp-controls-2.xml).

## Повтор проверки пользовательских полей ЛКП, 2026-12-04

Первая серия четырёх целевых nodeid завершилась четырьмя ERROR в setup до работы с полями. У `test_create_custom_field_lkp[lkp]` истёк таймаут `sidebar_button`, у остальных трёх — `user_email_input`. [JUnit первой серии](../reports/custom-field-20261203/lkp-targets-20261204.xml).

В связанных контролях вне baseline `tests/test_settings_custom_lkp.py::test_create_custom_field2_lkp[lkp]` прошёл полностью, а `tests/test_settings_custom_lkp.py::test_edit_custom_field2_lkp[lkp]` остановился в setup по `sidebar_button`. При таймауте на `producer.vezubr.com/` документ имел HTTP 200 и состояние `complete`, в DOM оставалось поле пароля. [JUnit контролей](../reports/custom-field-20261203/lkp-controls-20261204.xml), [диагностика](../reports/custom-field-20261203/lkp-controls-20261204-setup.jsonl).

| Группа | Nodeid | Итог повторной серии |
|---|---|---|
| Gf5800683973a | `tests/test_settings_custom_lkp.py::test_create_custom_field_lkp[lkp]` | **PASS** от setup до teardown |
| G50008f6a069a | `tests/test_settings_custom_lkp.py::test_edit_custom_field_lkp[lkp]` | **BLOCKED**, ERROR в setup, Chrome `ERR_TIMED_OUT` на `/login` |
| G4628eddaa0af | `tests/test_settings_custom_lkp.py::test_delete_custom_field_lkp[lkp]` | **BLOCKED**, ERROR в setup, Chrome `ERR_TIMED_OUT` на `/login` |
| Gf4a972e76dfa | `tests/test_settings_custom_lkp.py::test_delete_custom_field2_lkp[lkp]` | **FAIL** при ожидании `click_ok` во время создания исходного поля. Отдельная попытка диагностики завершилась ERROR в setup по `sidebar_button` |

Команды из корня проекта:

~~~powershell
$runner = 'reports/custom-field-20261203'
$targets = @(
    'tests/test_settings_custom_lkp.py::test_create_custom_field_lkp[lkp]'
    'tests/test_settings_custom_lkp.py::test_edit_custom_field_lkp[lkp]'
    'tests/test_settings_custom_lkp.py::test_delete_custom_field_lkp[lkp]'
    'tests/test_settings_custom_lkp.py::test_delete_custom_field2_lkp[lkp]'
)
./.venv/Scripts/python.exe "$runner/run.py" lkp-targets-20261204 @targets
./.venv/Scripts/python.exe "$runner/run-setup-diagnostic.py" lkp-controls-20261204 'tests/test_settings_custom_lkp.py::test_create_custom_field2_lkp[lkp]' 'tests/test_settings_custom_lkp.py::test_edit_custom_field2_lkp[lkp]' --tb=line
./.venv/Scripts/python.exe "$runner/run-setup-diagnostic.py" lkp-targets-20261204-recheck @targets
./.venv/Scripts/python.exe "$runner/run-setup-diagnostic.py" lkp-delete2-20261204-save 'tests/test_settings_custom_lkp.py::test_delete_custom_field2_lkp[lkp]'
~~~

[JUnit повторной серии](../reports/custom-field-20261203/lkp-targets-20261204-recheck.xml), [изоляция второго удаления](../reports/custom-field-20261203/lkp-delete2-20261204-save.xml). Код сценариев сохранился. Добавлена диагностическая обёртка в reports. Сверка 178 уникальных записей baseline и JUnit от 2026-12-03 подтвердила, что все четыре nodeid уже были учтены. Прирост **0**. После стабилизации входа повторить три неподтверждённых целевых теста и контроль редактирования. Если таймаут сохранения повторится, сопоставить его со статусом запроса сохранения.

## Проверка пользовательских полей ЛКП после исправлений, 2026-12-04

Полная последовательная серия на STAGE (com) завершилась **6 PASS** за 291,26 с, включая setup и teardown.

| Группа | Nodeid | Итог |
|---|---|---|
| Gf5800683973a | `tests/test_settings_custom_lkp.py::test_create_custom_field_lkp[lkp]` | PASS, 91,411 с |
| G50008f6a069a | `tests/test_settings_custom_lkp.py::test_edit_custom_field_lkp[lkp]` | PASS, 78,774 с |
| G4628eddaa0af | `tests/test_settings_custom_lkp.py::test_delete_custom_field_lkp[lkp]` | PASS, 44,824 с |
| Gf4a972e76dfa | `tests/test_settings_custom_lkp.py::test_delete_custom_field2_lkp[lkp]` | PASS, 43,551 с |
| Контроль | `tests/test_settings_custom_lkp.py::test_create_custom_field2_lkp[lkp]` | PASS, 14,302 с |
| Контроль | `tests/test_settings_custom_lkp.py::test_edit_custom_field2_lkp[lkp]` | PASS, 18,363 с |

Команда:

~~~powershell
./.venv/Scripts/python.exe reports/custom-field-20261203/run-setup-diagnostic.py lkp-postfix-20261204 'tests/test_settings_custom_lkp.py::test_create_custom_field_lkp[lkp]' 'tests/test_settings_custom_lkp.py::test_edit_custom_field_lkp[lkp]' 'tests/test_settings_custom_lkp.py::test_delete_custom_field_lkp[lkp]' 'tests/test_settings_custom_lkp.py::test_delete_custom_field2_lkp[lkp]' 'tests/test_settings_custom_lkp.py::test_create_custom_field2_lkp[lkp]' 'tests/test_settings_custom_lkp.py::test_edit_custom_field2_lkp[lkp]'
~~~

[JUnit](../reports/custom-field-20261203/lkp-postfix-20261204.xml). Сверка 178 уникальных nodeid baseline подтвердила четыре совпадения. Все четыре уже учтены по прогону от 2026-12-03. Прирост **0**, оба контроля вне baseline. Код тестов при проверке не менялся. Повтор по этой группе завершён.

## G59cba91ff802 — пользовательские поля ЛКЗ, 2026-12-04

`tests/test_settings_custom_lkz.py::test_one_custom_settings_lkz[lkz]` — **PASS**, полный прогон на STAGE (com), 58,08 с. До задачи сохранённого PASS для этого nodeid не было. В baseline позиционный `done_pop_up` совпал со скрытой кнопкой регистрации. В `tests/test_settings_custom_lkz.py` переиспользованы Page Object ЛКЭ и ЛКП с подбором кнопок по диалогу, редактированием и удалением по ключу собственной строки. Прогон подтвердил создание поля, изменение его сущности и типа, добавление, редактирование и удаление значения, отмену удаления поля и отсутствие поля после подтверждённого удаления и перезагрузки.

Команда: `./.venv/Scripts/python.exe reports/custom-field-20261203/run-setup-diagnostic.py lkz-one-chrome-20261204 'tests/test_settings_custom_lkz.py::test_one_custom_settings_lkz[lkz]' --tb=line`. Обёртка передаёт `--domain=com -o addopts= --reruns 0`. Первый запуск в песочнице завершился ERROR в setup из-за `DevToolsActivePort`, рабочий повтор выполнен в локальном Chrome вне песочницы. Прирост — **1** уникальный baseline PASS. Следующий шаг — полный прогон G527aa68d492e. [Итоговый JUnit](../reports/custom-field-20261203/lkz-one-chrome-20261204.xml), [первый запуск](../reports/custom-field-20261203/lkz-one-20261204.xml).

## G527aa68d492e — пользовательские поля ЛКЗ, 2026-12-04

`tests/test_settings_custom_lkz.py::test_two_custom_settings_lkz[lkz]` — **PASS**, полный прогон на STAGE (com), 53,27 с. До задачи сохранённого PASS для этого nodeid не было. В baseline под именем `name_value` диагностировалась кнопка сохранения значения `save_unique_value`. Её позиционный XPath совпал со скрытой кнопкой регистрации. В `tests/test_settings_custom_lkz.py` переиспользовано подтверждение «Сохранить» в диалоге с полем «Наименование значения». Прогон подтвердил добавление трёх значений, сохранение поля «Рейс», перевод в числовое поле «Договор» и отсутствие собственной записи после удаления и перезагрузки.

Команда: `./.venv/Scripts/python.exe reports/custom-field-20261203/run-setup-diagnostic.py lkz-two-chrome-20261204 'tests/test_settings_custom_lkz.py::test_two_custom_settings_lkz[lkz]' --tb=line`. Обёртка передаёт `--domain=com -o addopts= --reruns 0`. Прирост — **1** уникальный baseline PASS, суммарно по двум группам **+2**. Общие Page Object не менялись, прежние PASS ЛКЭ и ЛКП повторно не запускались. Обе группы закрыты. Следующий шаг — следующая задача по PLAN. [JUnit](../reports/custom-field-20261203/lkz-two-chrome-20261204.xml).

## G922e00083aaa — создание пользователя ЛКП, 2026-12-04

`tests/test_user_add_lkp.py::test_user_add_lkp[lkp]` — **PASS**, полный прогон на STAGE (com) от setup до teardown в локальном Chrome, 68,89 с. В baseline `confirm_button` совпадал с двумя кнопками. В двух прежних полных запусках окно «Регистрация в ЭПД» прерывало сценарий до подтверждения создания, а проверка обработчика 2026-12-02 дошла до успешного setup. Текущий прогон подтвердил весь сценарий, включая проверку сообщения о создании и клик по `OK`. Код при проверке не менялся.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
./.venv/Scripts/python.exe -m pytest 'tests/test_user_add_lkp.py::test_user_add_lkp[lkp]' --domain=com -q --tb=line -o addopts= --reruns 0 --show-capture=no --junitxml=reports/user-add-lkp-20261204/full.xml
```

[JUnit](../reports/user-add-lkp-20261204/full.xml) подтверждает 1 PASS, 0 FAIL, 0 ошибок setup/teardown и 0 пропусков. Прирост **1 уникальный baseline PASS**, прежний BLOCKED_EDO по этому nodeid закрыт. Другие сценарии исходной группы в этом прогоне не запускались. Следующий шаг по целевому nodeid не требуется.

## G2a6a1773cde8 — дополнительное соглашение с перевозчиком в ЛКЗ, 2026-12-04

`tests/test_extra_agreement_add_lkz.py::test_extra_agreements_producer_add_lkz[lkz]` — **PASS**, полный прогон на STAGE (com) в локальном Chrome, 95,19 с. В baseline клик по кнопке подтверждения перехватил `ant-modal-wrap`. Заголовок перекрывающего окна не зафиксирован. Прогон с текущим обработчиком окна ЭПД и `ExtraAgreementAdd.confirm_add_button`, который выбирает `OK` по тексту, подтвердил создание ДУ, удаление по номеру созданной записи и её отсутствие после перезагрузки. Код не потребовал правок.

```powershell
$env:HEADLESS = 'false'
$env:USE_SELENOID = 'false'
./.venv/Scripts/python.exe -m pytest 'tests/test_extra_agreement_add_lkz.py::test_extra_agreements_producer_add_lkz[lkz]' --domain=com -q --tb=line -o addopts= --reruns 0 --show-capture=no --junitxml=reports/extra-agreement-producer-lkz-20261204/full.xml
```

По группе **1 PASS, 0 FAIL, 0 BLOCKED, 0 NOT RUN**. Пропусков и ошибок setup/teardown нет. В baseline у nodeid одна запись, предыдущего подтверждённого PASS нет. Прирост **1 уникальный baseline PASS**. Группа закрыта. [JUnit](../reports/extra-agreement-producer-lkz-20261204/full.xml).


## STAGE-RECHECK-20261204 — повтор остатка после общих исправлений

Сверка 178 уникальных baseline nodeid дала 109 PASS, 9 FIXED_PENDING_BACKEND, 17 отложенных и 43 кандидата. Из прежней очереди исключены четыре поля ЛКП по [полному JUnit](../reports/custom-field-20261203/lkp-postfix-20261204.xml) и предыдущей записи PROGRESS. Два более поздних PASS ЭПД подтверждены по трём фазам в [JSONL](../reports/epd-recheck-20261202-synthetic-1.jsonl).

Команда из корня проекта `./.venv/Scripts/python.exe reports/stage-recheck-20261204-chrome/run.py`. Обёртка передала точные nodeid в одном процессе с `--domain=com -q --tb=short -o addopts= -o maxfail=0 -p no:rerunfailures`, `HEADLESS=false` и `USE_SELENOID=false`. В песочнице получено 43 ошибки запуска Chrome с DevToolsActivePort; контроль и итоговый прогон выполнены вне песочницы. Код автотестов не менялся.

Итог **9 PASS, 33 FAIL, 1 ERROR setup, 0 NOT RUN**, без пропусков и повтора. Прирост **9 уникальных baseline nodeid**, с 109 до 118.

- `tests/test_filter_lke.py::test_filter_gm_lke[lke]`
- `tests/test_filter_lkz.py::test_filter_assignment1_lkz[lkz]`
- `tests/test_user_operations_lke.py::test_user_contractor_lke[lke]`
- `tests/test_user_edit_lke.py::test_user_responsible_fo_client_lke[lke]`
- `tests/test_user_edit_lke.py::test_user_responsible_fo_producer_lke[lke]`
- `tests/test_tariff_edit_lke.py::test_tariff_ltl_copy_lke[lke]`
- `tests/test_tariff_edit_lkp.py::test_tariff_ltl_copy_lkp[lkp]`
- `tests/test_tariff_edit_lkp.py::test_ftl_ml_tariff_copy_lkp[lkp]`
- `tests/test_tariff_edit_lkz.py::test_ftl_ml_tariff_copy_lkz[lkz]`

| Группа | Тестов | Свежие наблюдения и следующий шаг |
|---|---:|---|
| NAV-ORDERS · Боковое меню рейсов | 5 | Пять сценариев вызывают отсутствующий SideBar.order_hover. Сверить действующие маршруты для рейсов, отложенных и регулярных заказов по ролям. |
| NAV-INSURERS · Вход в список страховщиков ЛКЭ | 1 | SideBar не содержит insurers_list_button_lke. Проверить целевой пункт меню ЛКЭ и его отличие от других ролей. |
| NAV-REGISTRY · Переходы к старым реестрам в сценариях сортировки | 2 | Таймауты двух разных пунктов старых реестров после перехода в /registries/create/self. Сверить маршрут каждой роли. |
| NAV-LEGACY-FTL · Активные старые заявки в ЛКП | 1 | Таймаут ftl_active_list_button на /request-list. Проверить маршрут между новым и старым разделами. |
| TARIFF-LUO · Сохранение копии ЛУО | 3 | В ЛКЭ таймаут кнопки подтверждения, в ЛКП и ЛКЗ не появился ожидаемый экран списка. Формы копирования открыты, дайджесты показывают кнопку OK. Сверить текст диалога и ответ сохранения по ролям. |
| TARIFF-FTL-CC · Подтверждение копии FTL «Город — Город» | 2 | В ЛКП и ЛКЗ после сохранения форма остаётся открытой, confirm_button недоступна. Проверить ответ на сохранение и наличие диалога. Прежняя ошибка определения города в этой серии не установлена. |
| TARIFF-FTL-ML · Подтверждение копии FTL «Пробег» в ЛКЭ | 1 | Таймаут confirm_button на форме копирования. Сверить состояние редактора тарифной сетки и ответ сохранения. ЛКП и ЛКЗ прошли эту серию. |
| TARIFF-LTL-ADD · Результат создания LTL в ЛКЗ | 1 | Таймаут элемента с ожидаемым результатом сохранения на форме создания, в дайджесте видна кнопка OK. Установить текст диалога и итог запроса. |
| FILTER-ROUTES · Данные и выдача фильтров рейсов | 3 | В выдаче не найден ожидаемый рейс. Проверить наличие тестовой записи, её доступность для роли и параметры запроса отдельно для застрахованных и обычных рейсов. |
| FILTER-REQUESTS · Выдача фильтров новых заявок | 3 | В ЛКЭ не выполнена отрицательная проверка, в ЛКП отсутствует ожидаемая запись, в ЛКЗ недоступен request_status. Сопоставить тестовые записи, параметры фильтров и доступность поля по каждой роли. |
| FILTER-USERS · Фильтры пользователей ЛКЭ и ЛКП | 2 | В ЛКЭ недоступна опция подразделения, в ЛКП отсутствует ожидаемый пользователь. Проверить опорные записи и применение фильтра. |
| FILTER-CARGO · Фильтр типа грузоместа в ЛКЗ | 1 | После выбора типа отсутствует ожидаемая запись. Проверить её наличие и поля фильтра. |
| FILTER-NEGATIVE · Отрицательные проверки в ЛКЗ | 2 | Проверка отсутствия текста падает в списке заданий и в настройках ответственного. Определить источник текста в каждом сценарии и проверить состояние фильтра или прав; общий дефект не установлен. |
| CARGO-FORM · Грузоместа ЛКЭ | 2 | Собственное ГМ: reset_button ищется на форме создания. Внутреннее ГМ: код ТН ВЭД отсутствует после сохранения и перезагрузки. Сверить переход в список и сохранение кода как два независимых отказа. |
| INSURANCE-CONTRACT · Привязка страхового договора в ЛКП | 1 | Таймаут insurance_contract_select_lkp в настройках контрагента. Проверить наличие и доступность нужного тестового договора в списке. |
| PERSONAL-SETTINGS · Верхнее меню и личные настройки | 2 | В ЛКЭ недоступен clients_list_button, в ЛКЗ недоступна опция «Заявки». Сверить меню и права каждой роли. |
| REGISTRY-HEADING · Заголовок формы реестра ЛКЭ | 1 | Вместо «Формирование реестров от Подрядчика» заголовок «Формирование реестров от Перевозчика». Сверить требования и выбранный маршрут. |
| SETUP-LKZ · Подготовка сценария фильтра пользователей ЛКЗ | 1 | В base_test_with_login таймаут sidebar_button через 17 с. Тело теста не началось. Отдельно проверить состояние кабинета после авторизации. |

[Отчёт с точными nodeid, статусами и артефактами по каждой группе](../reports/stage-recheck-20261204-chrome/RESULTS.md). Изменены PROGRESS.md, KNOWN_ISSUES.md и PLAN.md; отчёты выделены в отдельные каталоги. Следующий шаг — сверка текущих маршрутов NAV-ORDERS и проверка представителя, затем остальных затронутых тестов. Подтверждение почтовых сценариев зависит от исправления доставки, 17 сценариев заявок остаются в заключительном этапе.

## NAV-ORDERS — меню старых рейсов, 2026-12-04

В пяти исходных JSON из [массового прогона](../reports/stage-recheck-20261204-chrome/RESULTS.md) `failed_locator=null`. Исключение возникало до обращения к Selenium. Вызовы пяти сценариев в `tests/test_filter_old_ftl.py` переведены с отсутствующего `SideBar.order_hover` на действующий `orders_old_hover`. После первого полного прогона в списке рейсов ЛКЭ явно выбран весь период после каждого сброса. Для статуса регулярных рейсов ЛКЗ используется выбор пункта без поля ввода. Проверки результатов фильтрации сохранены.

В ЛКЭ и ЛКЗ в «Рейсы OLD версия» найдено по одному видимому доступному пункту для каждого списка. `orders` ведёт на `/orders`, `ordersDeffered` — на `/deferred`, `ordersRegular` — на `/regular-orders`. В ЛКП подтверждён только `orders`. Пунктов отложенных и регулярных рейсов в проверенном подменю ЛКП нет. [Сверка DOM и переходов](../reports/nav-orders-20261204/menu.jsonl).

| Baseline ID | Nodeid | Итог | Точка отказа |
|---|---|---|---|
| G6c6e20da5d20 | `tests/test_filter_old_ftl.py::test_filter_delayed_order_lke[lke]` | [FAIL](../reports/nav-orders-20261204/remaining/run.xml) | В выдаче `clientNumber=vb-81` нет ожидаемой записи `25-67-2448`. |
| G5fa5797d37c8 | `tests/test_filter_old_ftl.py::test_filter_order_ftl_lke[lke]` | [FAIL](../reports/nav-orders-20261204/lke-all-time/run.xml) | Весь период восстановил проверки по номерам рейса и заявки. В выдаче стадии «Подбор» отсутствует `R-25-36-2447-1`. |
| G9c57b290519e | `tests/test_filter_old_ftl.py::test_filter_order_ftl_lkz[lkz]` | [FAIL](../reports/nav-orders-20261204/remaining/run.xml) | Проверки по номерам прошли. В выдаче стадии «Подбор» отсутствует `R-25-311-2448-1`. |
| G0c5b1432e84d | `tests/test_filter_old_ftl.py::test_filter_regular_order_lke[lke]` | [FAIL](../reports/nav-orders-20261204/remaining/run.xml) | В выдаче фильтра названия нет шаблона «картограф». |
| Gf06155aa8a3a | `tests/test_filter_old_ftl.py::test_filter_regular_order_lkz[lkz]` | [FAIL](../reports/nav-orders-20261204/status-and-controls/run.xml) | Выбор «Активный» прошёл. Шаблон `25-172973` точечно найден только в выдаче неактивных. |

Контроль общей навигации `tests/test_sidebar.py::test_sidebar_lkz[lkz]` и `tests/test_sidebar.py::test_sidebar_lkp[lkp]` — оба PASS. В ЛКЭ проверены все три целевых перехода в отдельной браузерной сессии. [JUnit контроля](../reports/nav-orders-20261204/status-and-controls/run.xml), [три фазы pytest](../reports/nav-orders-20261204/status-and-controls/phases.jsonl).

Каждый точный nodeid запускался последовательно локальным `.venv/Scripts/python.exe` через `pytest.main` с параметрами `--domain=com -q --tb=short -o addopts= -o maxfail=0 --reruns 0 --show-capture=no --junitxml=<отчёт>`, `HEADLESS=false`, `USE_SELENOID=false`. Свежие JSON сохранены в отдельных каталогах отчёта. Первую ошибку старта Chrome в песочнице устранил запуск локального Chrome вне песочницы. Итог последней попытки каждого из пяти — **0 PASS, 5 FAIL в теле, 0 ERROR setup, 0 NOT RUN**. У всех пяти setup и teardown прошли. Прирост **0 уникальных baseline nodeid**, контроли и повторы в этот счёт не входят. В baseline остаются 118 PASS, 33 FAIL, 1 ERROR setup, 9 FIXED_PENDING_BACKEND и 17 на заключительном этапе.

Для полного PASS нужно сверить стадии опорных рейсов, доступность записей ЛКЭ и восстановить подходящую активную тестовую запись ЛКЗ либо подтвердить новый контракт. [Блокеры](KNOWN_ISSUES.md#nav-orders--опорные-данные-фильтров-старых-рейсов).

## NAV-ORDERS — продолжение ремонта фильтров старых рейсов, 2026-12-04

Продолжена диагностика фильтров после ремонта навигации. В `tests/test_filter_old_ftl.py` сценарий регулярных рейсов ЛКЗ проверяет переход шаблона «расписание 25-172973» из видимой выдачи неактивных в отсутствие среди активных, а также наличие активного проекта. Для типа рейса использованы проверенные сценарии «шаблон 1-11» и «ozon». Фильтрация типа теперь выбирает пункты по названиям. Для адресов подтверждены подача «ozon» в Санкт-Петербурге и доставка проекта в Сыктывкаре. В изменённых шагах ожидания привязаны к появлению или исчезновению конкретных строк. Общий PageObject не менялся. [Контроль опорных записей ЛКЗ](../reports/nav-orders-followup-20261204/lkz-template-filters.jsonl).

| Baseline ID | Nodeid | Текущий статус | Результат и следующий шаг |
|---|---|---|---|
| G6c6e20da5d20 | `tests/test_filter_old_ftl.py::test_filter_delayed_order_lke[lke]` | BLOCKED | Последний полный прогон FAIL. У доступной отложенной записи ЛКЭ пуст идентификатор. Нужна отложенная тестовая запись с известным идентификатором. |
| G5fa5797d37c8 | `tests/test_filter_old_ftl.py::test_filter_order_ftl_lke[lke]` | BLOCKED | Последний полный прогон FAIL. Рейс `R-25-36-2447-1` отменён системой, «Подбор» пуст. Нужны опорные рейсы в заданных стадиях. |
| G9c57b290519e | `tests/test_filter_old_ftl.py::test_filter_order_ftl_lkz[lkz]` | BLOCKED | Последний полный прогон FAIL. Рейс `R-25-311-2448-1` отменён системой, альтернативный рейс «Ожидает Подрядчика» не входит в «Подбор». Нужны опорные рейсы в заданных стадиях. |
| G0c5b1432e84d | `tests/test_filter_old_ftl.py::test_filter_regular_order_lke[lke]` | BLOCKED | Последний полный прогон FAIL. Списки активных и неактивных шаблонов пусты. Нужны шаблоны, доступные тестовой роли ЛКЭ. |
| Gf06155aa8a3a | `tests/test_filter_old_ftl.py::test_filter_regular_order_lkz[lkz]` | [PASS](../reports/nav-orders-followup-20261204/regular-lkz-fixtures/run.xml) | Прошли setup, тело со всеми фильтрами и teardown. Chrome и ChromeDriver завершились. |

Команда `.\.venv\Scripts\python.exe -m pytest -p nav_orders_observer "tests/test_filter_old_ftl.py::test_filter_regular_order_lkz[lkz]" --domain=com -q --tb=short -o addopts= -o maxfail=0 --reruns 0 --show-capture=no --junitxml <отчёт>`. `HEADLESS=false`, `USE_SELENOID=false`. Наблюдатель из каталога отчёта сохраняет фазы pytest и проверку завершения процессов. В первой попытке был слишком узкий локатор для полного названия неактивного шаблона. Итоговый прогон выполнен после сверки названия и остальных данных. [Первый JUnit](../reports/nav-orders-followup-20261204/regular-lkz-status/run.xml), [фазы итогового прогона](../reports/nav-orders-followup-20261204/regular-lkz-fixtures/phases.jsonl).

Итог по пяти уникальным nodeid — **1 PASS и 4 BLOCKED**, последний полный результат четырёх — FAIL. Ошибок setup и teardown в итоговом прогоне нет. В этом продолжении повторный pytest для четырёх заблокированных тестов не запускался. Прирост baseline **+1**, всего **119 PASS**. Ранее подтверждённые навигационные контроли повторно не запускались, поскольку новый дифф затрагивает тело одного теста. [Оставшиеся блокеры](KNOWN_ISSUES.md#nav-orders--опорные-данные-фильтров-старых-рейсов).

## NAV-ORDERS — отложенные и регулярные рейсы ЛКЭ, 2026-12-04

По согласованному изменению объёма в `tests/test_filter_old_ftl.py` из отложенных рейсов ЛКЭ убрана проверка идентификатора `vb-81`. Сохранены открытие списка и положительная и отрицательная проверки номера заявки. Регулярные рейсы ЛКЭ переведены на шаблон `AUTO_1X` со скриншота пользователя. Тест проверяет название, появление шаблона в активной выдаче, пустой список при выборе «Не активный», включение для городской и исключение для междугородней перевозки и соответствие адресов подачи и доставки.

| Baseline ID | Nodeid | Итог |
|---|---|---|
| G6c6e20da5d20 | `tests/test_filter_old_ftl.py::test_filter_delayed_order_lke[lke]` | PASS |
| G0c5b1432e84d | `tests/test_filter_old_ftl.py::test_filter_regular_order_lke[lke]` | PASS |

Запуск `.\.venv\Scripts\python.exe -m pytest -p nav_orders_observer "tests/test_filter_old_ftl.py::test_filter_delayed_order_lke[lke]" "tests/test_filter_old_ftl.py::test_filter_regular_order_lke[lke]" --domain=com -q --tb=short -o addopts= -o maxfail=0 --reruns 0 --show-capture=no --junitxml <отчёт>`. Локальный Chrome, `HEADLESS=false`, `USE_SELENOID=false`. Для обоих прошли setup, тело и teardown. Chrome и ChromeDriver завершились. [JUnit](../reports/nav-orders-lke-20261204/initial/run.xml), [фазы](../reports/nav-orders-lke-20261204/initial/phases.jsonl).

Прирост baseline **+2**, всего **121 уникальный PASS**. Тесты всех FTL-рейсов ЛКЭ и ЛКЗ остаются BLOCKED до обсуждения и в этот прогон не входили. Регулярные рейсы ЛКЗ уже учтены в предыдущем прогоне. Общая навигация в этом изменении не затронута.

## NAV-ORDERS — все FTL-рейсы OLD в ЛКЭ и ЛКЗ, 2026-12-04

Оба сценария переходят через «Рейсы OLD версия → Все рейсы (OLD)». По согласованному сокращению объёма из `tests/test_filter_old_ftl.py` убраны «Подбор» и «Исполнение» в обеих ролях. Их прежние опорные рейсы отменены системой. В ЛКЭ дополнительно убраны проверка «Отменён» с отсутствующей заявкой `25-17-2447` и проверка ответственного, под которым не появился ожидаемый рейс `R-25-36-2447-1`. При первом сокращении ЛКЗ прошёл целиком. В ЛКЭ блоки с отсутствующими записями выявлены последовательно на отдельных полных прогонах.

| Baseline ID | Nodeid | Итог | Оставшиеся проверки |
|---|---|---|---|
| G5fa5797d37c8 | `tests/test_filter_old_ftl.py::test_filter_order_ftl_lke[lke]` | [PASS](../reports/nav-orders-final-20261204/lke-confirmed-filters/run.xml) | Номер рейса, номер заявки, «Подтверждение и расчёт». |
| G9c57b290519e | `tests/test_filter_old_ftl.py::test_filter_order_ftl_lkz[lkz]` | [PASS](../reports/nav-orders-final-20261204/without-selection-execution/run.xml) | Номер рейса, номер заявки, «Подтверждение и расчёт», «Отменён», ответственный. |

Точные nodeid запускались последовательно командой `.\.venv\Scripts\python.exe -m pytest -p nav_orders_observer <nodeid...> --domain=com -q --tb=short -o addopts= -o maxfail=0 --reruns 0 --show-capture=no --junitxml <отчёт>`, `HEADLESS=false`, `USE_SELENOID=false`. Для обоих подтверждены setup, тело, teardown и завершение Chrome и ChromeDriver. [Фазы ЛКЭ](../reports/nav-orders-final-20261204/lke-confirmed-filters/phases.jsonl), [фазы ЛКЗ](../reports/nav-orders-final-20261204/without-selection-execution/phases.jsonl).

Итог продолжения **2 PASS**, прирост **+2 уникальных nodeid**. По NAV-ORDERS подтверждены **5 PASS**, в baseline **123 PASS**. Ранее подтверждённые сценарии не перезапускались. Новый дифф ограничен двумя тестами OLD.


## OLD-SCOPE — исходный пересмотр очереди 2026-12-04

Исторический срез. Актуальные статусы после уточнения приведены в следующей записи.

По решению от 04.12.2026 поддержка старых рейсов заканчивается после 2026 года. Сверены 29 nodeid рабочей очереди после NAV-ORDERS и 17 nodeid прежнего заключительного этапа по [отчёту серии](../reports/stage-recheck-20261204-chrome/RESULTS.md) и [списку отложенных тестов](../reports/stage-recheck-20261204-chrome/deferred.txt).

| Категория | В исходном остатке | LEGACY_OUT_OF_SCOPE | Осталось |
|---|---:|---:|---:|
| `test_order_ftl` | 4 | 4 | 0 |
| Другие сценарии старых рейсов | 10 | 9 | 1 |
| Актуальные `test_cdr_ftl` | 8 | 0 | 8 |
| Остальной поддерживаемый функционал | 24 | 0 | 24 |
| **Всего** | **46** | **13** | **33** |

| Baseline ID | Nodeid | Статус | Основание |
|---|---|---|---|
| G782a45b7df14 | `tests/test_order_ftl.py::test_ftl_order_lke[lke]` | LEGACY_OUT_OF_SCOPE | Сценарий test_order_ftl исключён решением от 04.12.2026. |
| G68aab70fd36c | `tests/test_order_ftl.py::test_ftl_order_lkz[lkz]` | LEGACY_OUT_OF_SCOPE | Сценарий test_order_ftl исключён решением от 04.12.2026. |
| Gbea2e8cbe385 | `tests/test_order_ftl.py::test_ftl_order_republish1_lke[lke]` | LEGACY_OUT_OF_SCOPE | Сценарий test_order_ftl исключён решением от 04.12.2026. |
| G3783278bfbca | `tests/test_order_ftl.py::test_ftl_order_republish2_lke[lke]` | LEGACY_OUT_OF_SCOPE | Сценарий test_order_ftl исключён решением от 04.12.2026. |
| G8dc9a3cb8371 | `tests/test_filter_old_ftl.py::test_filter_insured_order_lke[lke]` | LEGACY_OUT_OF_SCOPE | Отсутствует атрибут меню страховщиков. Дальше сценарий проверяет стадии OLD на фиксированных номерах. Нужны подтверждение маршрута ЛКЭ и сверка опорных данных. |
| Gb25846ecf39c | `tests/test_filter_old_ftl.py::test_filter_insured_order_lkp[lkp]` | LEGACY_OUT_OF_SCOPE | В выдаче застрахованных рейсов не найден ожидаемый рейс для стадии OLD. Нужны подтверждённые записи и статусы. |
| G0d730f89c43b | `tests/test_filter_old_ftl.py::test_filter_insured_order_lkz[lkz]` | LEGACY_OUT_OF_SCOPE | В выдаче застрахованных рейсов не найден ожидаемый рейс для стадии OLD. Нужны подтверждённые записи и статусы. |
| Gd650c692e7bc | `tests/test_filter_old_ftl.py::test_filter_old_ftl_lke[lke]` | LEGACY_OUT_OF_SCOPE | Создаёт опорную заявку OLD через API специально для фильтров. |
| G2b085664d63d | `tests/test_filter_old_ftl.py::test_filter_old_ftl_lkp[lkp]` | FAIL · низкий приоритет | Таймаут перехода из «Заявок». В сортировке ЛКП тот же список открывается через «Рейсы OLD версия». Проверить только этот локальный переход на существующих данных. |
| Gb171c58bb761 | `tests/test_filter_old_ftl.py::test_filter_old_ftl_lkz[lkz]` | LEGACY_OUT_OF_SCOPE | Создаёт опорную заявку OLD через API специально для фильтров. |
| G7fe8ce4f8be9 | `tests/test_filter_old_ftl.py::test_filter_order_ftl_lkp[lkp]` | LEGACY_OUT_OF_SCOPE | В выдаче всех рейсов OLD отсутствует ожидаемый опорный рейс. Понадобится сверить записи и их статусы для набора фильтров. |
| G7b0c6276fc61 | `tests/test_scenarios.py::test_scenario_one_lkz[lkz]` | LEGACY_OUT_OF_SCOPE | Сквозной процесс OLD от публикации до старых реестров. |
| Ga375c3f270d6 | `tests/test_sorting.py::test_sorting_orders_lke[lke]` | LEGACY_OUT_OF_SCOPE | Сортировки разделов OLD. Таймаут перехода к старой форме реестра при использовании меню OLD. Простая поправка маршрута не подтверждена. |
| G991ca1d8e52b | `tests/test_sorting.py::test_sorting_orders_lkp[lkp]` | LEGACY_OUT_OF_SCOPE | Сортировки разделов OLD. Таймаут перехода к старым транспортным документам при использовании меню OLD. Простая поправка маршрута не подтверждена. |

32 поддерживаемых сценария включают 21 FAIL и одну ERROR setup в рабочей очереди, восемь `test_cdr_ftl` и два `test_request_ftl_add` на заключительном этапе. С учётом одного низкоприоритетного OLD остаётся 33 сценария, а с девятью FIXED_PENDING_BACKEND — 42. Подтверждённых PASS по baseline по-прежнему 123, включая пять ранее завершённых сценариев NAV-ORDERS. Прирост PASS в этой сессии 0. LEGACY_OUT_OF_SCOPE учитывается отдельно от PASS.

Изменены PLAN.md, PROGRESS.md и KNOWN_ISSUES.md. В этой сессии запусков pytest не было. Следующая предложенная группа — TARIFF-LUO. Полная очередь и условия продолжения приведены в [PLAN.md](PLAN.md).


## OLD-SCOPE — уточнение по боковому меню 2026-12-04

По уточнению пользователя переходы по боковому меню остаются в ремонте, пока OLD-разделы доступны во фронтенде. При подтверждённой ошибке исправлять локатор. Внутренние фильтры OLD имеют низкий приоритет.

Три nodeid возвращены из LEGACY_OUT_OF_SCOPE. У NAV-LEGACY-FTL восстановлен обычный приоритет навигации. Последние фактические результаты всех четырёх сценариев — FAIL.

| Baseline ID | Nodeid | Текущий статус | Следующий шаг |
|---|---|---|---|
| G8dc9a3cb8371 | `tests/test_filter_old_ftl.py::test_filter_insured_order_lke[lke]` | FAIL · NAV-INSURERS | В ЛКЭ отсутствует атрибут `insurers_list_button_lke`. Проверить пункт «Страховые компании» для этой роли и исправить локатор при подтверждении. Фильтры внутри страницы имеют низкий приоритет. |
| G2b085664d63d | `tests/test_filter_old_ftl.py::test_filter_old_ftl_lkp[lkp]` | FAIL · NAV-LEGACY-FTL | Таймаут `ftl_active_list_button` в меню «Заявки» ЛКП. Сверить переход через «Рейсы OLD версия». Фильтры внутри страницы имеют низкий приоритет. |
| Ga375c3f270d6 | `tests/test_sorting.py::test_sorting_orders_lke[lke]` | FAIL · NAV-REGISTRY | У ЛКЭ таймаут `reg_producer_create_old_list_button`. Проверить пункт старой формы реестра, его локатор и открытие целевой страницы. |
| G991ca1d8e52b | `tests/test_sorting.py::test_sorting_orders_lkp[lkp]` | FAIL · NAV-REGISTRY | У ЛКП таймаут `transport_doc_old_list_button`. Проверить пункт старых транспортных документов, его локатор и открытие целевой страницы. |

Актуальный остаток из исходных 46 — 36 сценариев, из них 26 в рабочей очереди и 10 на заключительном этапе. Исключено 10 сценариев. Ещё 9 остаются FIXED_PENDING_BACKEND. Подтверждённых PASS по baseline 123, прирост 0. Следующая группа — NAV-REGISTRY.

Обновлены PLAN.md, PROGRESS.md и KNOWN_ISSUES.md. Код автотестов не менялся, запусков не было.
