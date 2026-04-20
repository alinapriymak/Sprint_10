import allure
import pytest
from utils.constants import Addresses, Tariffs


@allure.feature("Полный сценарий заказа такси")
class TestFullFlow:
    
    @allure.title("Полный сценарий заказа такси с тарифом Рабочий")
    def test_full_taxi_order_flow(self, main_page):
        with allure.step("Ввести адреса"):
            main_page.set_from_address(Addresses.ADDRESS_1)
            main_page.set_to_address(Addresses.ADDRESS_2)
        
        with allure.step("Выбрать 'Быстрый' маршрут и тип 'Такси'"):
            main_page.select_fast_route()
            main_page.select_taxi_type()
        
        with allure.step("Нажать 'Вызвать такси'"):
            main_page.click_call_taxi()
        
        with allure.step("Выбрать тариф 'Рабочий'"):
            main_page.select_tariff(Tariffs.WORK)
        
        with allure.step("Нажать 'Ввести номер и заказать'"):
            main_page.click_enter_number_and_order_button()
        
        with allure.step("Проверить окно ожидания машины"):
            assert main_page.is_searching_window_visible()
            assert main_page.get_searching_title()
            assert main_page.is_searching_timer_present()

    
    @allure.title("Проверка сохранения стоимости в деталях заказа")
    def test_price_matches_in_details(self, main_page):
        with allure.step("Ввести адреса"):
            main_page.set_from_address(Addresses.ADDRESS_1)
            main_page.set_to_address(Addresses.ADDRESS_2)
    
        with allure.step("Выбрать 'Быстрый' маршрут и тип 'Такси'"):
            main_page.select_fast_route()
            main_page.select_taxi_type()
    
        with allure.step("Нажать 'Вызвать такси'"):
            main_page.click_call_taxi()
    
        with allure.step("Выбрать тариф Рабочий"):
            main_page.select_tariff(Tariffs.WORK)
    
        with allure.step("Запомнить стоимость из тарифа"):
            tariff_price = main_page.get_price_info()
    
        with allure.step("Нажать 'Ввести номер и заказать'"):
            main_page.click_enter_number_and_order_button()
    
        with allure.step("Дождаться найденной машины"):
            main_page.wait_for_car_found()
    
        with allure.step("Открыть детали и проверить стоимость"):
            main_page.click_details_button()
            price_in_details = main_page.get_price_from_details()

            assert tariff_price == price_in_details
    


    @allure.title("Проверка отмены заказа")
    @pytest.mark.xfail(reason="Баг AAA-003: Окно заказа не закрывается при нажатии кнопки Отмена")
    def test_cancel_order(self, main_page):
        with allure.step("Ввести адреса"):
            main_page.set_from_address(Addresses.ADDRESS_1)
            main_page.set_to_address(Addresses.ADDRESS_2)
        
        with allure.step("Выбрать 'Быстрый' маршрут и тип 'Такси'"):
            main_page.select_fast_route()
            main_page.select_taxi_type()
        
        with allure.step("Нажать 'Вызвать такси'"):
            main_page.click_call_taxi()
        
        with allure.step("Нажать 'Ввести номер и заказать'"):
            main_page.click_enter_number_and_order_button()
        
        with allure.step("Нажать Отмена в окне поиска"):
            main_page.click_cancel_button()
        
        with allure.step("Проверить, что окно заказа закрылось"):
            main_page.wait_for_order_window_closed()

            assert not main_page.is_found_car_window_visible()