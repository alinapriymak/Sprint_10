import allure
from utils.constants import Addresses


@allure.feature("Подготовка к заказу такси")
class TestTaxiPreparation:
    
    @allure.title("Проверка переключения между видами маршрута")
    def test_switching_between_route_types(self, main_page):
        with allure.step("Ввести адреса"):
            main_page.set_from_address(Addresses.ADDRESS_1)
            main_page.set_to_address(Addresses.ADDRESS_2)
        
        with allure.step("Получить информацию для Оптимального маршрута"):
            main_page.select_optimal_route()
            optimal_price = main_page.get_route_price()
            optimal_time = main_page.get_time_info()
    
        
        with allure.step("Получить информацию для Быстрого маршрута"):
            main_page.select_fast_route()
            fast_price = main_page.get_route_price()
            fast_time = main_page.get_time_info()
        
        with allure.step("Проверить, что информация отличается"):
            assert optimal_price != fast_price or optimal_time != fast_time
            

    
    @allure.title("Проверка активации типов передвижения при выборе 'Свой'")
    def test_custom_route_activates_all_travel_types(self, main_page):
        with allure.step("Ввести адреса"):
            main_page.set_from_address(Addresses.ADDRESS_1)
            main_page.set_to_address(Addresses.ADDRESS_2)
    
        with allure.step("Выбрать вид маршрута 'Свой'"):
            main_page.select_custom_route()
    
        with allure.step("Проверить, что все типы передвижения кликабельны"):
            assert main_page.are_all_travel_types_clickable()
            

    
    @allure.title("Проверка активности кнопки 'Вызвать такси' для быстрого маршрута")
    def test_call_taxi_button_active_for_fast_route(self, main_page):
        with allure.step("Ввести адреса"):
            main_page.set_from_address(Addresses.ADDRESS_1)
            main_page.set_to_address(Addresses.ADDRESS_2)
        
        with allure.step("Выбрать вид маршрута 'Быстрый'"):
            main_page.select_fast_route()
        
        with allure.step("Выбрать тип передвижения 'Такси'"):
            main_page.select_taxi_type()
        
        with allure.step("Проверить активность кнопки 'Вызвать такси'"):
            assert main_page.is_call_taxi_button_active()

    
    @allure.title("Проверка активности кнопки 'Забронировать' для типа Драйв")
    def test_book_button_active_for_drive_type(self, main_page):
        with allure.step("Ввести адреса"):
            main_page.set_from_address(Addresses.ADDRESS_1)
            main_page.set_to_address(Addresses.ADDRESS_2)
        
        with allure.step("Выбрать вид маршрута 'Свой'"):
            main_page.select_custom_route()
        
        with allure.step("Выбрать тип передвижения 'Драйв'"):
            main_page.select_drive_type()
        
        with allure.step("Проверить активность кнопки 'Забронировать'"):
            assert main_page.is_book_button_active()