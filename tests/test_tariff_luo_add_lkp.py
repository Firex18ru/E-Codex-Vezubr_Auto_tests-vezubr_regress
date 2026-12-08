import allure
import pytest
from helpers.tariff_setup import create_loader_tariff


@allure.story("Critical path test")
@allure.feature('Создание тарифов')
@allure.description('ЛКП. Тест создания ПРР тарифа: название - ПРР-timestamp, спец. - Грузчик, '
                    'минималка/доплата/МКАД - Рандом')
@pytest.mark.parametrize('base_fixture', ['lkp'], indirect=True)  # Параметризация роли
def test_luo_tariff_add_lkp(base_fixture, domain):
    # Инициализация базовых объектов через фикстуру
    base, sidebar = base_fixture

    # Переход к списку тарифов
    sidebar.move_and_click(move_to=sidebar.directories_hover, click_to=sidebar.tariffs_list_button,
                           do_assert=True, wait="lst")

    create_loader_tariff(base, f"ПРР-{base.get_timestamp()}")
