# План ремонта регресса Vezubr

Срез на 2026-12-03, обновлён 2026-12-04. Источники: [baseline `20261201-131550`](baseline/20261201-131550/), [индекс падений](failures_summary.md), [PROGRESS.md](PROGRESS.md), [KNOWN_ISSUES.md](KNOWN_ISSUES.md) и сохранённые результаты в [reports](../reports/). Сверка выполнена по точному pytest nodeid с параметром роли.

## Сводка по baseline

| Статус | Уникальных nodeid |
|---|---:|
| Подтверждённый PASS | **105** |
| FIXED_PENDING_BACKEND | **9** |
| OBSOLETE в baseline | **0** |
| Ранее обработаны, восстановление не подтверждено | **17** |
| Ещё не обработаны | **47** |
| **Всего** | **178** |

- PASS подтверждён полным прогоном на STAGE. Учтены 92 уникальных результата по JUnit и два более поздних полных PASS из [повтора ЭДО](../reports/epd-recheck-20261202-synthetic-1.jsonl): создание LTL в ЛКЭ и ЛУО в ЛКЗ. В JSONL для обоих прошли setup, call и teardown. Поздние полные прогоны заменяют прежний статус. Setup-only, ручная диагностика и остановки до завершения сценария в PASS не входят. Контрольные сценарии вошли только при совпадении с baseline, по одному разу на nodeid.
- Из прежней очереди закрыты ещё 7 уникальных nodeid по полным прогонам от 2026-12-03. В остатке 17 ранее обработанных сценариев: 13 с последним сохранённым FAIL или ERROR и 4 без полного прогона после предметной диагностики или правки общего шага. Краткое упоминание соседнего сценария оставляет его в очереди первичного ремонта. Например, LTL ЛКЗ с отсутствующим сообщением после сохранения обнаружен при проверке потребителей, отдельный ремонт не проводился.
- 2026-12-04 добавлены два ранее не учтённых полных PASS пользовательских полей ЛКЗ (G59cba91ff802 и G527aa68d492e). [PROGRESS.md](PROGRESS.md).
- В PROGRESS отмечены **5 OBSOLETE вне baseline**. Это `test_registration_new_lkz`, `test_registration_new_lke`, `test_registration_new_lkp`, `test_create_inner_client`, `test_create_inner_producer` из прежнего `tests/test_registration.py`. Их исключение не меняет знаменатель 178.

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

## Очередь ремонта — 64 сценария

В остатке 64 уникальных nodeid, из них 17 относятся к отложенному этапу создания и обработки заявок. Пять предыдущих задач закрыты с приростом 7 уникальных PASS по [PROGRESS.md](PROGRESS.md): Gfd8f6707b773 (1), G62b9a4cd0f12 (1), Gb8c358bf3035 + G57d8dea830b1 (2), G46faa8ea3344 + Gccc2c0e692fa (2), G35e83da40fed (1).

### Ближайшие задачи — 5 сценариев

В карточках указаны исходные ID. Симптомы взяты из baseline и последующих прогонов. Сложность предварительная. В каждой задаче сначала проверить представителя, затем остальные целевые nodeid и связанные ранее зелёные сценарии.

**1. Gf5800683973a + Gf4a972e76dfa + G4628eddaa0af + G50008f6a069a — пользовательские поля ЛКП, 4 сценария** · `custom_page.CustomFieldParam`, `custom_page.Settings` · средняя. При создании скрыт `confirm_add`. В одном удалении у `delete_ok` два совпадения, в другом не найдена кнопка `delete_field`. При редактировании не найдена `edit_field`. Сверить активный диалог и действия по ключу собственной строки с подходом, проверенным в ЛКЭ.

- `Gf5800683973a` · `tests/test_settings_custom_lkp.py::test_create_custom_field_lkp[lkp]`
- `Gf4a972e76dfa` · `tests/test_settings_custom_lkp.py::test_delete_custom_field2_lkp[lkp]`
- `G4628eddaa0af` · `tests/test_settings_custom_lkp.py::test_delete_custom_field_lkp[lkp]`
- `G50008f6a069a` · `tests/test_settings_custom_lkp.py::test_edit_custom_field_lkp[lkp]`

**2. G94ffe54d2f92 — редактирование собственного грузоместа в ЛКЭ, 1 сценарий** · `cargo_place_list_page.CargoPlaceList` · средняя. Для `reset_button` в baseline нет совпадений, URL указывает на форму добавления. Проверить переход к списку и состояние фильтров перед поиском собственной записи.

- `tests/test_cargo_place_edit.py::test_cargo_place_edit_own_lke[lke]`

### Остальные локальные формы

**Ga2aa2c5e08d0 — 1** · `tariff_ltl_add_page.LTLTariffAdd` · средняя. После сохранения нет элемента с ожидаемым сообщением. Проверить результат операции и состояние формы ЛКЗ.

- `tests/test_tariff_ltl_add_lkz.py::test_ltl_tariff_add_lkz[lkz]` · первичный ремонт

### Роли, фильтры и тестовые данные

Сверять права, стабильные тестовые записи и бизнес-смысл проверок. Причины, выведенные из baseline, проверить на представителях.

**G57b0897eb5ad + G880409209f52 + G340c7ec83421 — 3** · `profile_page.UsersFilter` · средняя. В ЛКЭ ожидается удалённое подразделение. В ЛКП и ЛКЗ отсутствуют ожидаемые пользователи в выдаче. Проверить доступных опорных пользователей и фильтр каждой роли.

- `G57b0897eb5ad` · `tests/test_filter_lke.py::test_filter_users_lke[lke]` · ранее диагностирован / NOT RUN
- `G880409209f52` · `tests/test_filter_lkp.py::test_filter_users_lkp[lkp]` · первичный ремонт
- `G340c7ec83421` · `tests/test_filter_lkz.py::test_filter_users_lkz[lkz]` · первичный ремонт

**Gc7961486d81a + Gcfb755a19bbd — 2** · `filters_gm_lkz_lke_page.GmFilters` · средняя. В обеих ролях отсутствует одна и та же ожидаемая запись ГМ. Проверить наличие, видимость и значения фильтров.

- `Gc7961486d81a` · `tests/test_filter_lke.py::test_filter_gm_lke[lke]` · первичный ремонт
- `Gcfb755a19bbd` · `tests/test_filter_lkz.py::test_filter_gm_lkz[lkz]` · первичный ремонт

**G925f7cdbe67c + Ge618c8d615f7 — 2** · `GmFilters / sidebar.SideBar` · средняя. Задания ЛКЗ. В одном тесте строка таблицы перекрывает пункт списка. Во втором выдача содержит запись для отрицательной проверки. Проверять причины отдельно.

- `G925f7cdbe67c` · `tests/test_filter_lkz.py::test_filter_assignment1_lkz[lkz]` · первичный ремонт
- `Ge618c8d615f7` · `tests/test_filter_lkz.py::test_filter_assignment2_lkz[lkz]` · первичный ремонт

**G7c2d010c495e + Gd4f8361d70d8 — 2** · `user_add_page.User / contractor_list_page.ContractorList` · средняя–сложная. У назначения не найден `choice_contractor`, у фильтра ответственных отсутствует ожидаемый результат. Сверить данные, роль и текущие шаги каждой ветки.

- `Gd4f8361d70d8` · `tests/test_filter_lkz.py::test_filter_user_responsible_lkz[lkz]` · первичный ремонт
- `G7c2d010c495e` · `tests/test_user_operations_lke.py::test_user_contractor_lke[lke]` · первичный ремонт

**Gcc9b223d1c9d — 1** · `contractor_page.Contractor` · средняя–сложная. В списке привязки нет договора с фиксированным номером. Проверить видимость и однозначный выбор тестового договора в ЛКП.

- `tests/test_insurance_operations.py::test_insurance_contract_attach_lkp[lkp]` · ранее диагностирован / NOT RUN

**Ge823f8bdf37c + G212415764e83 — 2** · `topbar.TopBar / settings_page.PersonalSettingsParams` · средняя–сложная. В ЛКЭ скрыт `clients_list_button`, в ЛКЗ отсутствует опция «Заявки». Сверить меню и контракт доступа каждой роли.

- `Ge823f8bdf37c` · `tests/test_topbar.py::test_topbar_lke[lke]` · первичный ремонт
- `G212415764e83` · `tests/test_topbar.py::test_topbar_lkz[lkz]` · первичный ремонт

**G5fa5797d37c8 + G9c57b290519e + G6c6e20da5d20 + G0c5b1432e84d + Gf06155aa8a3a — 5** · `sidebar.SideBar` · средняя–сложная. Тесты чтения рейсов, отложенных и регулярных заказов вызывают отсутствующий `order_hover`. Проверить действующий маршрут каждой роли и данные после перехода.

- `G6c6e20da5d20` · `tests/test_filter_old_ftl.py::test_filter_delayed_order_lke[lke]` · первичный ремонт
- `G5fa5797d37c8` · `tests/test_filter_old_ftl.py::test_filter_order_ftl_lke[lke]` · первичный ремонт
- `G9c57b290519e` · `tests/test_filter_old_ftl.py::test_filter_order_ftl_lkz[lkz]` · первичный ремонт
- `G0c5b1432e84d` · `tests/test_filter_old_ftl.py::test_filter_regular_order_lke[lke]` · первичный ремонт
- `Gf06155aa8a3a` · `tests/test_filter_old_ftl.py::test_filter_regular_order_lkz[lkz]` · первичный ремонт

**G8dc9a3cb8371 + Gb25846ecf39c + G0d730f89c43b + G7fe8ce4f8be9 — 4** · `sidebar.SideBar` · средняя–сложная. В ЛКЭ отсутствует атрибут меню страховщиков. В остальных сценариях отсутствуют ожидаемые записи рейсов. Разделить навигацию и проверку выборки.

- `G8dc9a3cb8371` · `tests/test_filter_old_ftl.py::test_filter_insured_order_lke[lke]` · первичный ремонт
- `Gb25846ecf39c` · `tests/test_filter_old_ftl.py::test_filter_insured_order_lkp[lkp]` · первичный ремонт
- `G0d730f89c43b` · `tests/test_filter_old_ftl.py::test_filter_insured_order_lkz[lkz]` · первичный ремонт
- `G7fe8ce4f8be9` · `tests/test_filter_old_ftl.py::test_filter_order_ftl_lkp[lkp]` · первичный ремонт

**G75f80aa56c5e + G572348b6fb03 + G4f2f8c86c7bf + G2b085664d63d — 4** · `filters_new_ftl_page.NewFtlFilters / sidebar.SideBar` · средняя–сложная. Чтение списков. В новых заявках не найдены ожидаемые записи, в старом списке ЛКП не найден `ftl_active_list_button`. Сверить роль, маршрут и тестовую выдачу.

- `G75f80aa56c5e` · `tests/test_filter_new_ftl.py::test_filters_new_ftl_lke[lke]` · первичный ремонт
- `G572348b6fb03` · `tests/test_filter_new_ftl.py::test_filters_new_ftl_lkp[lkp]` · первичный ремонт
- `G4f2f8c86c7bf` · `tests/test_filter_new_ftl.py::test_filters_new_ftl_lkz[lkz]` · первичный ремонт
- `G2b085664d63d` · `tests/test_filter_old_ftl.py::test_filter_old_ftl_lkp[lkp]` · первичный ремонт

**G27ee3d82f91b + Ga375c3f270d6 + G991ca1d8e52b — 3** · `sidebar.SideBar` · средняя–сложная. Навигация на страницы реестров. Проверка заголовка расходится с фактическим маршрутом, два пункта прежнего меню скрыты. Проверить назначение переходов до ремонта сортировки.

- `G27ee3d82f91b` · `tests/test_sidebar.py::test_sidebar_lke[lke]` · первичный ремонт
- `Ga375c3f270d6` · `tests/test_sorting.py::test_sorting_orders_lke[lke]` · первичный ремонт
- `G991ca1d8e52b` · `tests/test_sorting.py::test_sorting_orders_lkp[lkp]` · первичный ремонт

### Сохранение данных и открытые блокеры

Возвращаться к заблокированным сценариям по условиям из KNOWN_ISSUES.

**G4656eb694bdb — 1** · `cargo_place_add_page.CargoPlaceAdd` · сложная. Окно создания закрывается. После сохранения и перезагрузки не подтверждается код ТН ВЭД. Сверить передачу и отображение значения.

- `tests/test_cargo_place_edit.py::test_cargo_place_edit_inner_lke[lke]` · ранее FAIL

**G922e00083aaa — 2** · `user_add_page.User` · сложная. После назначения ответственности список пуст, чекбокс отключён. `USER-RESPONSIBILITY-CHECKBOX` требует подтвердить активную таблицу и сохранение назначения.

- `tests/test_user_edit_lke.py::test_user_responsible_fo_client_lke[lke]` · ранее FAIL
- `tests/test_user_edit_lke.py::test_user_responsible_fo_producer_lke[lke]` · ранее ERROR

**G04c12acb69f6 — 2** · `tariff_ltl_add_page.LTLTariffAdd` · средняя–сложная. Полный повтор ЛКЭ и ЛКП после исправления ЭДО. Подтвердить безопасную ветку «Нет» и сохранность исходного тарифа.

- `tests/test_tariff_edit_lke.py::test_tariff_ltl_copy_lke[lke]` · ранее ERROR
- `tests/test_tariff_edit_lkp.py::test_tariff_ltl_copy_lkp[lkp]` · ранее ERROR

**G76e0bdac7040 — 3** · `tariff_luo_add_page.LUOTariffAdd` · сложная. Проверить безопасную ветку сохранения исходника и валидацию целых значений при копировании.

- `tests/test_tariff_edit_lke.py::test_tariff_luo_copy_lke[lke]` · ранее ERROR
- `tests/test_tariff_edit_lkp.py::test_tariff_luo_copy_lkp[lkp]` · ранее ERROR
- `tests/test_tariff_edit_lkz.py::test_tariff_luo_copy_lkz[lkz]` · ранее ERROR

**G423fd96374a5 — 2** · `tariff_ftl_add_page.FTLTariffAdd` · сложная. У фиксированных FTL падает разрешение исходных городов. Сверить маршрут и причину отказа отдельно от «Пробега».

- `tests/test_tariff_edit_lkp.py::test_tariff_ftl_cc_copy_lkp[lkp]` · ранее FAIL
- `tests/test_tariff_edit_lkz.py::test_tariff_ftl_cc_copy_lkz[lkz]` · ранее FAIL

**G423fd96374a5 + G236056ba3c54 — 3** · `tariff_ftl_add_page.FTLTariffAdd` · сложная. У «Пробега» ЛКП/ЛКЗ HTTP 400 на дробных стоимостях. В ЛКЭ вероятен неверный тип исходника. Проверить тип, целочисленный контракт и сохранение стоимости.

- `G236056ba3c54` · `tests/test_tariff_edit_lke.py::test_ftl_ml_tariff_copy_lke[lke]` · ранее диагностирован / NOT RUN
- `G423fd96374a5` · `tests/test_tariff_edit_lkp.py::test_ftl_ml_tariff_copy_lkp[lkp]` · ранее FAIL
- `G423fd96374a5` · `tests/test_tariff_edit_lkz.py::test_ftl_ml_tariff_copy_lkz[lkz]` · ранее FAIL

### Заключительный этап — создание и обработка заявок

Сюда входят публикация, перепубликация, подтверждение, доставка, сквозной сценарий и фильтры, которые сами создают заявку через API. Сначала подтвердить свои тестовые сущности и адресатов на STAGE.

**G859e4dc9a9c6 + Ga47a903232f1 — 5** · `cdr_ftl_page.AddCdr` · сложная. В форме создания FTL отсутствует селектор адреса, в LTL отсутствует кнопка нового ГМ. Проверить данные и переключение формы для каждого типа.

- `G859e4dc9a9c6` · `tests/test_cdr_ftl.py::test_add_new_ftl_lkz_asr[lkz]` · первичный ремонт
- `G859e4dc9a9c6` · `tests/test_cdr_ftl.py::test_add_new_ftl_lkz_dop[lkz]` · первичный ремонт
- `G859e4dc9a9c6` · `tests/test_cdr_ftl.py::test_add_new_ftl_lkz_lke[lkz]` · первичный ремонт
- `G859e4dc9a9c6` · `tests/test_cdr_ftl.py::test_add_new_ftl_lkz_lkp[lkz]` · первичный ремонт
- `Ga47a903232f1` · `tests/test_cdr_ftl.py::test_add_new_ltl_lkz[lkz]` · первичный ремонт

**G4656eb694bdb — 2** · `cargo_place_add_page.CargoPlaceAdd` · сложная. Создание без публикации остановилось в setup под модальным слоем. Перепубликация отложена до подтверждения тестовых получателей.

- `tests/test_request_ftl_add.py::test_ftl_request_no_publish_add_lkz[lkz]` · ранее ERROR
- `tests/test_request_ftl_add.py::test_ftl_request_republish_lke[lke]` · ранее диагностирован / NOT RUN

**G782a45b7df14 + G68aab70fd36c + G3783278bfbca + Gbea2e8cbe385 — 4** · `request_old_ftl_add_page.FTLAdd / SideBar` · сложная. Старые FTL. В формах скрыта публикация или отсутствует «Продолжить». В одном сценарии перепубликации меню перекрыто. Проверить готовность формы и переход к своей заявке.

- `G782a45b7df14` · `tests/test_order_ftl.py::test_ftl_order_lke[lke]` · первичный ремонт
- `G68aab70fd36c` · `tests/test_order_ftl.py::test_ftl_order_lkz[lkz]` · первичный ремонт
- `Gbea2e8cbe385` · `tests/test_order_ftl.py::test_ftl_order_republish1_lke[lke]` · первичный ремонт
- `G3783278bfbca` · `tests/test_order_ftl.py::test_ftl_order_republish2_lke[lke]` · первичный ремонт

**Gb3efca1be6f8 — 3** · `cdr_ftl_page.AddCdr` · сложная. В списке заявок не найден элемент открытия для подтверждения, доставки и перепубликации. Проверить создание, права, состояния и поиск записи по ID.

- `tests/test_cdr_ftl.py::test_confirm_new_ftl_lke_lkp[lkp]` · первичный ремонт
- `tests/test_cdr_ftl.py::test_lkp_confirm_delivery[lkp]` · первичный ремонт
- `tests/test_cdr_ftl.py::test_republishing_new_ftl_lke_lkp[lke]` · первичный ремонт

**Gd650c692e7bc + Gb171c58bb761 — 2** · `filters_old_ftl_page.OldFTL` · сложная. Сценарии создают заявку через API. Сопоставить результат создания и видимость ожидаемой заявки в выдаче каждой роли.

- `Gd650c692e7bc` · `tests/test_filter_old_ftl.py::test_filter_old_ftl_lke[lke]` · первичный ремонт
- `Gb171c58bb761` · `tests/test_filter_old_ftl.py::test_filter_old_ftl_lkz[lkz]` · первичный ремонт

**G7b0c6276fc61 — 1** · `request_old_ftl_add_page.FTLAdd` · сложная. Сквозной сценарий. Публикацию перекрывает раскрытый список Ant Design. Проверить штатное закрытие списка и весь оставшийся путь.

- `tests/test_scenarios.py::test_scenario_one_lkz[lkz]` · первичный ремонт

## Проверка и учёт

Для каждой группы сначала проверить представителя, затем последовательно выполнить оставшиеся точные nodeid и связанные ранее зелёные сценарии на STAGE (`--domain=com`). Полный PASS требует успешных setup, тела и teardown. После двух неудачных попыток устранения одной причины зафиксировать BLOCKED или NEEDS HUMAN с доказательствами. После каждой группы обновлять PROGRESS, а открытые блокеры и вопросы контракта фиксировать в KNOWN_ISSUES. Полный регресс запускать только по команде пользователя.
