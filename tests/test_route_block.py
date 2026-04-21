import allure
import pytest
from utils.constants import Addresses


@allure.feature("Отрисовка блока с выбором маршрута")
class TestRouteBlock:
    
    @allure.title("Проверка отображения блока с выбором маршрута для разных адресов")
    def test_route_block_displayed_for_different_addresses(self, main_page):
        with allure.step("Ввести адрес 'Откуда'"):
            main_page.set_from_address(Addresses.ADDRESS_1)
        
        with allure.step("Ввести адрес 'Куда'"):
            main_page.set_to_address(Addresses.ADDRESS_2)
        
        with allure.step("Проверить отображение блока с выбором маршрута"):
            assert main_page.is_route_selection_block_present()
    


    @allure.title("Проверка блока с выбором маршрута для одинаковых адресов")
    @pytest.mark.xfail(reason="Баг AAA-002: В блоке выбора маршрута отображается 'Авто Бесплатно', вместо 'Авто Бесплатно В пути 0 мин.'")
    def test_route_block_for_same_addresses(self, main_page):
        with allure.step("Ввести одинаковые адреса"):
            main_page.set_from_address(Addresses.ADDRESS_1)
            main_page.set_to_address(Addresses.ADDRESS_1)
        
        with allure.step("Проверить отображение блока с выбором маршрута"):
            assert main_page.is_route_selection_block_present()
        
        with allure.step("Проверить текст сообщения"):
            message = main_page.get_route_block_message()
            expected_message = "Авто Бесплатно В пути 0 мин."
            assert expected_message in message