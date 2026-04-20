import allure
import pytest
from utils.constants import Addresses, Tariffs, TariffDescriptions
from locators.main_page_locators import MainPageLocators


@allure.feature("Заказ тарифа Такси")
class TestTaxiOrder:
    
    @allure.title("Проверка открытия формы заказа со всеми тарифами")
    def test_order_form_with_all_tariffs(self, main_page):
        with allure.step("Ввести адреса"):
            main_page.set_from_address(Addresses.ADDRESS_1)
            main_page.set_to_address(Addresses.ADDRESS_2)
        
        with allure.step("Выбрать 'Быстрый' маршрут и тип 'Такси'"):
            main_page.select_fast_route()
            main_page.select_taxi_type()
        
        with allure.step("Нажать 'Вызвать такси'"):
            main_page.click_call_taxi()
        
        with allure.step("Проверить открытие формы заказа"):
            assert main_page.is_order_form_visible()
        
        with allure.step("Проверить наличие всех 6 тарифов"):
            assert main_page.are_all_tariffs_present()

    
    @allure.title("Проверка всплывающих подсказок тарифов")
    @pytest.mark.xfail(reason="Баг AAA-001: Перепутаны тексты описаний тарифов 'Сонный' и 'Разговорчивый'")
    def test_tariff_tooltips(self, main_page):
        with allure.step("Ввести адреса"):
            main_page.set_from_address(Addresses.ADDRESS_1)
            main_page.set_to_address(Addresses.ADDRESS_2)
        
        with allure.step("Выбрать 'Быстрый' маршрут и тип 'Такси'"):
            main_page.select_fast_route()
            main_page.select_taxi_type()
        
        with allure.step("Нажать 'Вызвать такси'"):
            main_page.click_call_taxi()
        
        tariffs_to_check = [
            (Tariffs.WORK, TariffDescriptions.WORK),
            (Tariffs.SLEEPY, TariffDescriptions.SLEEPY),
            (Tariffs.VACATION, TariffDescriptions.VACATION),
            (Tariffs.TALKATIVE, TariffDescriptions.TALKATIVE),
            (Tariffs.COMFORTING, TariffDescriptions.COMFORTING),
            (Tariffs.GLOSSY, TariffDescriptions.GLOSSY)
        ]
        
        for tariff_name, expected_description in tariffs_to_check:
            with allure.step(f"Проверить описание тарифа '{tariff_name}'"):
                main_page.select_tariff(tariff_name)
                main_page.hover_tariff_info_icon()
                tooltip_text = main_page.get_tooltip_text()

                assert expected_description in tooltip_text
                
    
    @allure.title("Проверка наличия полей формы заказа")
    def test_order_form_fields_present(self, main_page):
        with allure.step("Ввести адреса"):
            main_page.set_from_address(Addresses.ADDRESS_1)
            main_page.set_to_address(Addresses.ADDRESS_2)
        
        with allure.step("Выбрать 'Быстрый' маршрут и тип 'Такси'"):
            main_page.select_fast_route()
            main_page.select_taxi_type()
        
        with allure.step("Нажать 'Вызвать такси'"):
            main_page.click_call_taxi()
        
        with allure.step("Проверить наличие поля Телефон"):
            assert main_page.is_element_present(MainPageLocators.PHONE_FIELD)
        
        with allure.step("Проверить наличие поля Способ оплаты"):
            assert main_page.is_element_present(MainPageLocators.PAYMENT_FIELD)
        
        with allure.step("Проверить наличие поля Комментарий водителю"):
            assert main_page.is_element_present(MainPageLocators.COMMENT_FIELD)