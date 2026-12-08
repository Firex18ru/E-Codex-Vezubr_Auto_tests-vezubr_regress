Структура автотестов

├── api_pages
│   ├── __init__.py
│   ├── client.py
│   ├── create_entities.py
│   ├── data_generator.py
│   ├── driver_data_generator.py
│   ├── drivers.py
│   ├── task.py
│   ├── task_data_generator.py
│   ├── tests_api.py
│   └── update_entities.py
├── assets
│   └── style.css
├── base
│   ├── __init__.py
│   └── base_class.py
├── downloads
├── helpers
│   ├── __init__.py
│   └── download_helper.py
├── pages
│   ├── generator
│   ├── __init__.py
│   ├── address_add_page.py
│   ├── address_list_page.py
│   ├── admin_page.py
│   ├── agreement_add_page.py
│   ├── agreement_page.py
│   ├── cargo_place_add_page.py
│   ├── cargo_place_list_page.py
│   ├── cdr_ftl_page.py
│   ├── cdr_ltl_page.py
│   ├── clients_list_page.py
│   ├── contractor_list_page.py
│   ├── contractor_page.py
│   ├── custom_field_param_page.py
│   ├── custom_page.py
│   ├── driver_add_page.py
│   ├── driver_list_page.py
│   ├── extra_agreement_add_page.py
│   ├── filter_directory_page.py
│   ├── filter_page.py
│   ├── filters_gm_lkz_lke_page.py
│   ├── filters_new_ftl_page.py
│   ├── filters_old_ftl_page.py
│   ├── group_page.py
│   ├── history_journal_page.py
│   ├── insurance_contract_add_page.py
│   ├── insurer_page.py
│   ├── insurers_list_page.py
│   ├── loader_add_page.py
│   ├── loader_list_page.py
│   ├── login.py
│   ├── login_page.py
│   ├── notifications_page.py
│   ├── producers_list_page.py
│   ├── profile_page.py
│   ├── registration_page.py
│   ├── registries_old_page.py
│   ├── request_delivery_add_page.py
│   ├── request_old_ftl_add_page.py
│   ├── request_old_ftl_list_page.py
│   ├── setting_page.py
│   ├── settings_company_page.py
│   ├── settings_page.py
│   ├── shipment_task_page.py
│   ├── sidebar.py
│   ├── sms_center_page.py
│   ├── tariff_ftl_add_page.py
│   ├── tariff_ltl_add_page.py
│   ├── tariff_luo_add_page.py
│   ├── tariffs_list_page.py
│   ├── topbar.py
│   ├── transport_add_page.py
│   ├── transports_list_page.py
│   ├── uploading_documents_page.py
│   └── user_add_page.py
├── resource
│   ├── linux
│   │   ├── chromedriver
│   │   └── THIRD_PARTY_NOTICES.chromedriver
│   ├── windows
│   │   ├── chromedriver.exe
│   │   ├── LICENSE.chromedriver
│   │   └── THIRD_PARTY_NOTICES.chromedriver
│   └── __init__.py
├── screens
├── scripts
│   ├── __init__.py
│   └── run_tests_and_report.py
├── tests
│   ├── assets
│   │   └── style.css
│   ├── __init__.py
│   ├── base_test.py
│   ├── conftest.py
│   ├── conftest_api.py
│   ├── test_address_add.py
│   ├── test_address_edit.py
│   ├── test_address_routing.py
│   ├── test_admin.py
│   ├── test_agreement_add_lke.py
│   ├── test_agreement_add_lkp.py
│   ├── test_agreement_add_lkz.py
│   ├── test_api_login.py
│   ├── test_cargo_place_add.py
│   ├── test_cargo_place_edit.py
│   ├── test_cargo_place_operations.py
│   ├── test_cdr_ftl.py
│   ├── test_delegation_to_lke_lkp.py
│   ├── test_delegation_to_lke_lkz.py
│   ├── test_delegation_to_user_lke.py
│   ├── test_driver_add_lke.py
│   ├── test_driver_add_lkp.py
│   ├── test_driver_edit_lke.py
│   ├── test_driver_edit_lkp.py
│   ├── test_extra_agreement_add_lke.py
│   ├── test_extra_agreement_add_lkp.py
│   ├── test_extra_agreement_add_lkz.py
│   ├── test_filter_directory_lke.py
│   ├── test_filter_directory_lkp.py
│   ├── test_filter_directory_lkz.py
│   ├── test_filter_lke.py
│   ├── test_filter_lkp.py
│   ├── test_filter_lkz.py
│   ├── test_filter_new_ftl.py
│   ├── test_filter_old_ftl.py
│   ├── test_group_lke.py
│   ├── test_history_lke.py
│   ├── test_history_lkp.py
│   ├── test_history_lkz.py
│   ├── test_insurance_add.py
│   ├── test_insurance_operations.py
│   ├── test_loader_add.py
│   ├── test_loader_edit.py
│   ├── test_notifications_lke.py
│   ├── test_notifications_lkp.py
│   ├── test_notifications_lkz.py
│   ├── test_order_ftl.py
│   ├── test_profile_edit.py
│   ├── test_registration.py
│   ├── test_registration_new.py
│   ├── test_request_ftl_add.py
│   ├── test_request_ltl_add.py
│   ├── test_scenarios.py
│   ├── test_settings_custom_lke.py
│   ├── test_settings_custom_lkp.py
│   ├── test_settings_custom_lkz.py
│   ├── test_shipment_task_add.py
│   ├── test_shipment_task_edit.py
│   ├── test_shipment_task_operations.py
│   ├── test_sidebar.py
│   ├── test_sorting.py
│   ├── test_subdivision_lke.py
│   ├── test_subdivision_lkp.py
│   ├── test_subdivision_lkz.py
│   ├── test_tariff_attach_lke.py
│   ├── test_tariff_attach_lkp.py
│   ├── test_tariff_attach_lkz.py
│   ├── test_tariff_edit_lke.py
│   ├── test_tariff_edit_lkp.py
│   ├── test_tariff_edit_lkz.py
│   ├── test_tariff_ftl_add_lke.py
│   ├── test_tariff_ftl_add_lkp.py
│   ├── test_tariff_ftl_add_lkz.py
│   ├── test_tariff_ltl_add_lke.py
│   ├── test_tariff_ltl_add_lkp.py
│   ├── test_tariff_ltl_add_lkz.py
│   ├── test_tariff_luo_add_lke.py
│   ├── test_tariff_luo_add_lkp.py
│   ├── test_tariff_luo_add_lkz.py
│   ├── test_topbar.py
│   ├── test_uploading_documents.py
│   ├── test_user_add_lke.py
│   ├── test_user_add_lkp.py
│   ├── test_user_add_lkz.py
│   ├── test_user_delete.py
│   ├── test_user_edit_lke.py
│   ├── test_user_edit_lkp.py
│   ├── test_user_edit_lkz.py
│   ├── test_user_operations_lke.py
│   ├── test_vehicle_add_lke.py
│   ├── test_vehicle_add_lkp.py
│   ├── test_vehicle_edit_lke.py
│   └── test_vehicle_edit_lkp.py
├── utilities
│   ├── __init__.py
│   ├── flight_generator.py
│   ├── generator_new_ftl.py
│   ├── generator_old_ftl.py
│   ├── generator_old_request.py
│   └── get_token.py
├── export.bat
├── export_structure.py
├── files.txt
├── pytest.ini
├── README.md
└── requirements.txt