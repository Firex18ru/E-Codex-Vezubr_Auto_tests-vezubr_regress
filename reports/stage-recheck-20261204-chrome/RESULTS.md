# Повтор оставшихся сценариев STAGE — 2026-12-04

**43 теста · 9 PASS · 33 FAIL · 1 ERROR setup · 0 пропусков · 0 NOT RUN**. Длительность pytest 45.1 мин. Локальный Chrome 158, STAGE (com), один последовательный процесс. Плагин pytest-rerunfailures отключён.

Охват выведен из 178 уникальных nodeid baseline. Исключено 109 подтверждённых PASS, 9 FIXED_PENDING_BACKEND и 17 сценариев заключительного этапа. Четыре сценария пользовательских полей ЛКП из прежней очереди исключены по полному JUnit от 4 декабря. [Исходный PLAN](plan-before.md), [очередь](nodeids.txt), [исключённые PASS](prior-pass.txt), [почта](pending-backend.txt), [отложенные](deferred.txt).

Проверена согласованность [JUnit](run.xml), [фаз pytest](phases.jsonl) и [сбора](collected.txt). Первый диагностический запуск в песочнице остановился на старте Chrome у всех 43 сценариев. [Диагностический JUnit](../stage-recheck-20261204/run.xml).

## Новые уникальные PASS

- `tests/test_filter_lke.py::test_filter_gm_lke[lke]`
- `tests/test_filter_lkz.py::test_filter_assignment1_lkz[lkz]`
- `tests/test_user_operations_lke.py::test_user_contractor_lke[lke]`
- `tests/test_user_edit_lke.py::test_user_responsible_fo_client_lke[lke]`
- `tests/test_user_edit_lke.py::test_user_responsible_fo_producer_lke[lke]`
- `tests/test_tariff_edit_lke.py::test_tariff_ltl_copy_lke[lke]`
- `tests/test_tariff_edit_lkp.py::test_tariff_ltl_copy_lkp[lkp]`
- `tests/test_tariff_edit_lkp.py::test_ftl_ml_tariff_copy_lkp[lkp]`
- `tests/test_tariff_edit_lkz.py::test_ftl_ml_tariff_copy_lkz[lkz]`

## Текущие группы падений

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

Наблюдения относятся к фактической точке отказа. Там, где traceback и дайджест не доказывают причину, следующий шаг указан как проверка. Поле failed_locator в свежих JSON равно null, поэтому число совпадений по этим отчётам неизвестно.

## Результат по каждому nodeid

| № | Nodeid | Итог | Группа | Точка отказа | Доказательства |
|---:|---|---|---|---|---|
| 1 | `tests/test_cargo_place_edit.py::test_cargo_place_edit_own_lke[lke]` | FAIL | CARGO-FORM | Таймаут `reset_button` | [JSON](failures/tests_test_cargo_place_edit.py_test_cargo_place_edit_own_lke%5Blke%5D.json) · [экран](../../screens/tests_test_cargo_place_edit.py_test_cargo_place_edit_own_lke%5Blke%5D_2026.12.04.12.26.01.png) |
| 2 | `tests/test_tariff_ltl_add_lkz.py::test_ltl_tariff_add_lkz[lkz]` | FAIL | TARIFF-LTL-ADD | Таймаут `Reference element` | [JSON](failures/tests_test_tariff_ltl_add_lkz.py_test_ltl_tariff_add_lkz%5Blkz%5D.json) · [экран](../../screens/tests_test_tariff_ltl_add_lkz.py_test_ltl_tariff_add_lkz%5Blkz%5D_2026.12.04.12.27.13.png) |
| 3 | `tests/test_filter_lke.py::test_filter_users_lke[lke]` | FAIL | FILTER-USERS | Таймаут `subdivision_lke` | [JSON](failures/tests_test_filter_lke.py_test_filter_users_lke%5Blke%5D.json) · [экран](../../screens/tests_test_filter_lke.py_test_filter_users_lke%5Blke%5D_2026.12.04.12.29.06.png) |
| 4 | `tests/test_filter_lkp.py::test_filter_users_lkp[lkp]` | FAIL | FILTER-USERS | Ожидаемый текст отсутствует | [JSON](failures/tests_test_filter_lkp.py_test_filter_users_lkp%5Blkp%5D.json) · [экран](../../screens/tests_test_filter_lkp.py_test_filter_users_lkp%5Blkp%5D_2026.12.04.12.29.24.png) |
| 5 | `tests/test_filter_lkz.py::test_filter_users_lkz[lkz]` | ERROR setup | SETUP-LKZ | Таймаут sidebar_button при подготовке | [JUnit](run.xml) |
| 6 | `tests/test_filter_lke.py::test_filter_gm_lke[lke]` | PASS | — | — | [фазы](phases.jsonl) |
| 7 | `tests/test_filter_lkz.py::test_filter_gm_lkz[lkz]` | FAIL | FILTER-CARGO | Ожидаемый текст отсутствует | [JSON](failures/tests_test_filter_lkz.py_test_filter_gm_lkz%5Blkz%5D.json) · [экран](../../screens/tests_test_filter_lkz.py_test_filter_gm_lkz%5Blkz%5D_2026.12.04.12.32.38.png) |
| 8 | `tests/test_filter_lkz.py::test_filter_assignment1_lkz[lkz]` | PASS | — | — | [фазы](phases.jsonl) |
| 9 | `tests/test_filter_lkz.py::test_filter_assignment2_lkz[lkz]` | FAIL | FILTER-NEGATIVE | Текст найден вопреки проверке отсутствия | [JSON](failures/tests_test_filter_lkz.py_test_filter_assignment2_lkz%5Blkz%5D.json) · [экран](../../screens/tests_test_filter_lkz.py_test_filter_assignment2_lkz%5Blkz%5D_2026.12.04.12.34.51.png) |
| 10 | `tests/test_filter_lkz.py::test_filter_user_responsible_lkz[lkz]` | FAIL | FILTER-NEGATIVE | Текст найден вопреки проверке отсутствия | [JSON](failures/tests_test_filter_lkz.py_test_filter_user_responsible_lkz%5Blkz%5D.json) · [экран](../../screens/tests_test_filter_lkz.py_test_filter_user_responsible_lkz%5Blkz%5D_2026.12.04.12.36.04.png) |
| 11 | `tests/test_user_operations_lke.py::test_user_contractor_lke[lke]` | PASS | — | — | [фазы](phases.jsonl) |
| 12 | `tests/test_insurance_operations.py::test_insurance_contract_attach_lkp[lkp]` | FAIL | INSURANCE-CONTRACT | Таймаут `insurance_contract_select_lkp` | [JSON](failures/tests_test_insurance_operations.py_test_insurance_contract_attach_lkp%5Blkp%5D.json) · [экран](../../screens/tests_test_insurance_operations.py_test_insurance_contract_attach_lkp%5Blkp%5D_2026.12.04.12.39.34.png) |
| 13 | `tests/test_topbar.py::test_topbar_lke[lke]` | FAIL | PERSONAL-SETTINGS | Таймаут `clients_list_button` | [JSON](failures/tests_test_topbar.py_test_topbar_lke%5Blke%5D.json) · [экран](../../screens/tests_test_topbar.py_test_topbar_lke%5Blke%5D_2026.12.04.12.40.15.png) |
| 14 | `tests/test_topbar.py::test_topbar_lkz[lkz]` | FAIL | PERSONAL-SETTINGS | Таймаут `Option 'Заявки'` | [JSON](failures/tests_test_topbar.py_test_topbar_lkz%5Blkz%5D.json) · [экран](../../screens/tests_test_topbar.py_test_topbar_lkz%5Blkz%5D_2026.12.04.12.40.50.png) |
| 15 | `tests/test_filter_old_ftl.py::test_filter_delayed_order_lke[lke]` | FAIL | NAV-ORDERS | Отсутствует `order_hover` | [JSON](failures/tests_test_filter_old_ftl.py_test_filter_delayed_order_lke%5Blke%5D.json) · [экран](../../screens/tests_test_filter_old_ftl.py_test_filter_delayed_order_lke%5Blke%5D_2026.12.04.12.41.30.png) |
| 16 | `tests/test_filter_old_ftl.py::test_filter_order_ftl_lke[lke]` | FAIL | NAV-ORDERS | Отсутствует `order_hover` | [JSON](failures/tests_test_filter_old_ftl.py_test_filter_order_ftl_lke%5Blke%5D.json) · [экран](../../screens/tests_test_filter_old_ftl.py_test_filter_order_ftl_lke%5Blke%5D_2026.12.04.12.41.57.png) |
| 17 | `tests/test_filter_old_ftl.py::test_filter_order_ftl_lkz[lkz]` | FAIL | NAV-ORDERS | Отсутствует `order_hover` | [JSON](failures/tests_test_filter_old_ftl.py_test_filter_order_ftl_lkz%5Blkz%5D.json) · [экран](../../screens/tests_test_filter_old_ftl.py_test_filter_order_ftl_lkz%5Blkz%5D_2026.12.04.12.43.02.png) |
| 18 | `tests/test_filter_old_ftl.py::test_filter_regular_order_lke[lke]` | FAIL | NAV-ORDERS | Отсутствует `order_hover` | [JSON](failures/tests_test_filter_old_ftl.py_test_filter_regular_order_lke%5Blke%5D.json) · [экран](../../screens/tests_test_filter_old_ftl.py_test_filter_regular_order_lke%5Blke%5D_2026.12.04.12.43.40.png) |
| 19 | `tests/test_filter_old_ftl.py::test_filter_regular_order_lkz[lkz]` | FAIL | NAV-ORDERS | Отсутствует `order_hover` | [JSON](failures/tests_test_filter_old_ftl.py_test_filter_regular_order_lkz%5Blkz%5D.json) · [экран](../../screens/tests_test_filter_old_ftl.py_test_filter_regular_order_lkz%5Blkz%5D_2026.12.04.12.43.51.png) |
| 20 | `tests/test_filter_old_ftl.py::test_filter_insured_order_lke[lke]` | FAIL | NAV-INSURERS | Отсутствует `insurers_list_button_lke` | [JSON](failures/tests_test_filter_old_ftl.py_test_filter_insured_order_lke%5Blke%5D.json) · [экран](../../screens/tests_test_filter_old_ftl.py_test_filter_insured_order_lke%5Blke%5D_2026.12.04.12.44.56.png) |
| 21 | `tests/test_filter_old_ftl.py::test_filter_insured_order_lkp[lkp]` | FAIL | FILTER-ROUTES | Ожидаемый текст отсутствует | [JSON](failures/tests_test_filter_old_ftl.py_test_filter_insured_order_lkp%5Blkp%5D.json) · [экран](../../screens/tests_test_filter_old_ftl.py_test_filter_insured_order_lkp%5Blkp%5D_2026.12.04.12.45.13.png) |
| 22 | `tests/test_filter_old_ftl.py::test_filter_insured_order_lkz[lkz]` | FAIL | FILTER-ROUTES | Ожидаемый текст отсутствует | [JSON](failures/tests_test_filter_old_ftl.py_test_filter_insured_order_lkz%5Blkz%5D.json) · [экран](../../screens/tests_test_filter_old_ftl.py_test_filter_insured_order_lkz%5Blkz%5D_2026.12.04.12.45.32.png) |
| 23 | `tests/test_filter_old_ftl.py::test_filter_order_ftl_lkp[lkp]` | FAIL | FILTER-ROUTES | Ожидаемый текст отсутствует | [JSON](failures/tests_test_filter_old_ftl.py_test_filter_order_ftl_lkp%5Blkp%5D.json) · [экран](../../screens/tests_test_filter_old_ftl.py_test_filter_order_ftl_lkp%5Blkp%5D_2026.12.04.12.46.17.png) |
| 24 | `tests/test_filter_new_ftl.py::test_filters_new_ftl_lke[lke]` | FAIL | FILTER-REQUESTS | Текст найден вопреки проверке отсутствия | [JSON](failures/tests_test_filter_new_ftl.py_test_filters_new_ftl_lke%5Blke%5D.json) · [экран](../../screens/tests_test_filter_new_ftl.py_test_filters_new_ftl_lke%5Blke%5D_2026.12.04.12.47.57.png) |
| 25 | `tests/test_filter_new_ftl.py::test_filters_new_ftl_lkp[lkp]` | FAIL | FILTER-REQUESTS | Ожидаемый текст отсутствует | [JSON](failures/tests_test_filter_new_ftl.py_test_filters_new_ftl_lkp%5Blkp%5D.json) · [экран](../../screens/tests_test_filter_new_ftl.py_test_filters_new_ftl_lkp%5Blkp%5D_2026.12.04.12.48.18.png) |
| 26 | `tests/test_filter_new_ftl.py::test_filters_new_ftl_lkz[lkz]` | FAIL | FILTER-REQUESTS | Таймаут `request_status` | [JSON](failures/tests_test_filter_new_ftl.py_test_filters_new_ftl_lkz%5Blkz%5D.json) · [экран](../../screens/tests_test_filter_new_ftl.py_test_filters_new_ftl_lkz%5Blkz%5D_2026.12.04.12.49.00.png) |
| 27 | `tests/test_filter_old_ftl.py::test_filter_old_ftl_lkp[lkp]` | FAIL | NAV-LEGACY-FTL | Таймаут `ftl_active_list_button` | [JSON](failures/tests_test_filter_old_ftl.py_test_filter_old_ftl_lkp%5Blkp%5D.json) · [экран](../../screens/tests_test_filter_old_ftl.py_test_filter_old_ftl_lkp%5Blkp%5D_2026.12.04.12.49.23.png) |
| 28 | `tests/test_sidebar.py::test_sidebar_lke[lke]` | FAIL | REGISTRY-HEADING | Заголовок отличается | [JSON](failures/tests_test_sidebar.py_test_sidebar_lke%5Blke%5D.json) · [экран](../../screens/tests_test_sidebar.py_test_sidebar_lke%5Blke%5D_2026.12.04.12.50.50.png) |
| 29 | `tests/test_sorting.py::test_sorting_orders_lke[lke]` | FAIL | NAV-REGISTRY | Таймаут `reg_producer_create_old_list_button` | [JSON](failures/tests_test_sorting.py_test_sorting_orders_lke%5Blke%5D.json) · [экран](../../screens/tests_test_sorting.py_test_sorting_orders_lke%5Blke%5D_2026.12.04.12.55.32.png) |
| 30 | `tests/test_sorting.py::test_sorting_orders_lkp[lkp]` | FAIL | NAV-REGISTRY | Таймаут `transport_doc_old_list_button` | [JSON](failures/tests_test_sorting.py_test_sorting_orders_lkp%5Blkp%5D.json) · [экран](../../screens/tests_test_sorting.py_test_sorting_orders_lkp%5Blkp%5D_2026.12.04.12.58.36.png) |
| 31 | `tests/test_cargo_place_edit.py::test_cargo_place_edit_inner_lke[lke]` | FAIL | CARGO-FORM | Ожидаемый текст отсутствует | [JSON](failures/tests_test_cargo_place_edit.py_test_cargo_place_edit_inner_lke%5Blke%5D.json) · [экран](../../screens/tests_test_cargo_place_edit.py_test_cargo_place_edit_inner_lke%5Blke%5D_2026.12.04.12.59.42.png) |
| 32 | `tests/test_user_edit_lke.py::test_user_responsible_fo_client_lke[lke]` | PASS | — | — | [фазы](phases.jsonl) |
| 33 | `tests/test_user_edit_lke.py::test_user_responsible_fo_producer_lke[lke]` | PASS | — | — | [фазы](phases.jsonl) |
| 34 | `tests/test_tariff_edit_lke.py::test_tariff_ltl_copy_lke[lke]` | PASS | — | — | [фазы](phases.jsonl) |
| 35 | `tests/test_tariff_edit_lkp.py::test_tariff_ltl_copy_lkp[lkp]` | PASS | — | — | [фазы](phases.jsonl) |
| 36 | `tests/test_tariff_edit_lke.py::test_tariff_luo_copy_lke[lke]` | FAIL | TARIFF-LUO | Таймаут `confirm_button` | [JSON](failures/tests_test_tariff_edit_lke.py_test_tariff_luo_copy_lke%5Blke%5D.json) · [экран](../../screens/tests_test_tariff_edit_lke.py_test_tariff_luo_copy_lke%5Blke%5D_2026.12.04.13.03.04.png) |
| 37 | `tests/test_tariff_edit_lkp.py::test_tariff_luo_copy_lkp[lkp]` | FAIL | TARIFF-LUO | Таймаут `Reference element` | [JSON](failures/tests_test_tariff_edit_lkp.py_test_tariff_luo_copy_lkp%5Blkp%5D.json) · [экран](../../screens/tests_test_tariff_edit_lkp.py_test_tariff_luo_copy_lkp%5Blkp%5D_2026.12.04.13.03.43.png) |
| 38 | `tests/test_tariff_edit_lkz.py::test_tariff_luo_copy_lkz[lkz]` | FAIL | TARIFF-LUO | Таймаут `Reference element` | [JSON](failures/tests_test_tariff_edit_lkz.py_test_tariff_luo_copy_lkz%5Blkz%5D.json) · [экран](../../screens/tests_test_tariff_edit_lkz.py_test_tariff_luo_copy_lkz%5Blkz%5D_2026.12.04.13.05.04.png) |
| 39 | `tests/test_tariff_edit_lkp.py::test_tariff_ftl_cc_copy_lkp[lkp]` | FAIL | TARIFF-FTL-CC | Таймаут `confirm_button` | [JSON](failures/tests_test_tariff_edit_lkp.py_test_tariff_ftl_cc_copy_lkp%5Blkp%5D.json) · [экран](../../screens/tests_test_tariff_edit_lkp.py_test_tariff_ftl_cc_copy_lkp%5Blkp%5D_2026.12.04.13.05.33.png) |
| 40 | `tests/test_tariff_edit_lkz.py::test_tariff_ftl_cc_copy_lkz[lkz]` | FAIL | TARIFF-FTL-CC | Таймаут `confirm_button` | [JSON](failures/tests_test_tariff_edit_lkz.py_test_tariff_ftl_cc_copy_lkz%5Blkz%5D.json) · [экран](../../screens/tests_test_tariff_edit_lkz.py_test_tariff_ftl_cc_copy_lkz%5Blkz%5D_2026.12.04.13.06.57.png) |
| 41 | `tests/test_tariff_edit_lke.py::test_ftl_ml_tariff_copy_lke[lke]` | FAIL | TARIFF-FTL-ML | Таймаут `confirm_button` | [JSON](failures/tests_test_tariff_edit_lke.py_test_ftl_ml_tariff_copy_lke%5Blke%5D.json) · [экран](../../screens/tests_test_tariff_edit_lke.py_test_ftl_ml_tariff_copy_lke%5Blke%5D_2026.12.04.13.08.35.png) |
| 42 | `tests/test_tariff_edit_lkp.py::test_ftl_ml_tariff_copy_lkp[lkp]` | PASS | — | — | [фазы](phases.jsonl) |
| 43 | `tests/test_tariff_edit_lkz.py::test_ftl_ml_tariff_copy_lkz[lkz]` | PASS | — | — | [фазы](phases.jsonl) |
