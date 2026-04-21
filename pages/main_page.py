import allure
from pages.base_page import BasePage
from locators.main_page_locators import MainPageLocators 
from utils.urls import Urls
from selenium.webdriver.support import expected_conditions as EC
import re



class MainPage(BasePage):
    def __init__(self, driver):
        super().__init__(driver)
        self.verification_code = None
    
    @allure.step("Открыть главную страницу")
    def open(self):
        self.driver.get(Urls.BASE_URL)
        self.wait_for_page_load()
    

    @allure.step("Проверить загрузку страницы")
    def wait_for_page_load(self):
        self.wait.until(lambda d: d.execute_script("return document.readyState") == "complete")
        self.wait.until(EC.presence_of_element_located(MainPageLocators.FROM_FIELD))
    

    @allure.step("Ввести адрес 'Откуда': {address}")
    def set_from_address(self, address: str):
        element = self.find_element(MainPageLocators.FROM_FIELD)
        element.clear()
        element.send_keys(address)
        self.wait.until(lambda d: element.get_attribute("value") != "")

    
    @allure.step("Ввести адрес 'Куда': {address}")
    def set_to_address(self, address: str):
        element = self.find_element(MainPageLocators.TO_FIELD)
        element.clear()
        element.send_keys(address)
        self.wait.until(lambda d: element.get_attribute("value") != "")

    
    @allure.step("Построить маршрут")
    def build_route(self):
        self.click(MainPageLocators.BUILD_ROUTE_BUTTON)
        self.wait.until(EC.presence_of_element_located(MainPageLocators.ROUTE_SELECTION_BLOCK))

    
    @allure.step("Проверить наличие точки начала маршрута")
    def is_start_point_present(self) -> bool:
        return self.is_element_present(MainPageLocators.START_POINT, 5)
    
    
    @allure.step("Проверить наличие точки конца маршрута")
    def is_end_point_present(self) -> bool:
        return self.is_element_present(MainPageLocators.END_POINT, 5)
    
    
    @allure.step("Проверить наличие блока с выбором маршрута")
    def is_route_selection_block_present(self) -> bool:
        return self.is_element_visible(MainPageLocators.ROUTE_SELECTION_BLOCK, 10)
    
    
    @allure.step("Выбрать вид маршрута 'Оптимальный'")
    def select_optimal_route(self):
        self.click(MainPageLocators.OPTIMAL_TAB)

    

    @allure.step("Выбрать вид маршрута 'Быстрый'")
    def select_fast_route(self):
        self.click(MainPageLocators.FAST_TAB)
    

    
    @allure.step("Выбрать вид маршрута 'Свой'")
    def select_custom_route(self):
        self.click(MainPageLocators.CUSTOM_TAB)


    @allure.step("Получить цену маршрута")
    def get_route_price(self) -> str:
        price_element = self.find_element(MainPageLocators.ROUTE_PRICE)
        price_text = price_element.text
        return ''.join(filter(str.isdigit, price_text))


    @allure.step("Проверить, что все типы передвижения кликабельны")
    def are_all_travel_types_clickable(self) -> bool:
        disabled_types = self.driver.find_elements(*MainPageLocators.DISABLED_TYPES)
        return len(disabled_types) == 0

    
    @allure.step("Выбрать тип передвижения 'Такси'")
    def select_taxi_type(self):
        self.click(MainPageLocators.TAXI_TYPE)

    
    @allure.step("Выбрать тип передвижения 'Драйв'")
    def select_drive_type(self):
        self.click(MainPageLocators.DRIVE_TYPE)

    
    @allure.step("Нажать кнопку 'Вызвать такси'")
    def click_call_taxi(self):
        self.click(MainPageLocators.CALL_TAXI_BUTTON)
        self.wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_FORM))

    
    @allure.step("Проверить, что форма заказа открыта")
    def is_order_form_visible(self) -> bool:
        return self.is_element_visible(MainPageLocators.ORDER_FORM, 10)
    

    @allure.step("Проверить наличие всех 6 тарифов")
    def are_all_tariffs_present(self) -> bool:
        tariffs = [
            MainPageLocators.WORK_TARIFF,
            MainPageLocators.SLEEPY_TARIFF,
            MainPageLocators.VACATION_TARIFF,
            MainPageLocators.TALKATIVE_TARIFF,
            MainPageLocators.COMFORTING_TARIFF,
            MainPageLocators.GLOSSY_TARIFF
        ]
        for tariff in tariffs:
            if not self.is_element_present(tariff, 3):
                return False
        return True
    
    
    @allure.step("Выбрать тариф '{tariff_name}'")
    def select_tariff(self, tariff_name: str):
        tariffs_map = {
            "Рабочий": MainPageLocators.WORK_TARIFF,
            "Сонный": MainPageLocators.SLEEPY_TARIFF,
            "Отпускной": MainPageLocators.VACATION_TARIFF,
            "Разговорчивый": MainPageLocators.TALKATIVE_TARIFF,
            "Утешительный": MainPageLocators.COMFORTING_TARIFF,
            "Глянцевый": MainPageLocators.GLOSSY_TARIFF
        }
        self.click(tariffs_map[tariff_name])
        

    
    @allure.step("Навести курсор на иконку информации тарифа")
    def hover_tariff_info_icon(self):
        active_tariff = self.find_element(MainPageLocators.ACTIVE_TARIFF)
        info_icon = active_tariff.find_element(*MainPageLocators.TARIFF_INFO_ICON)
        self.hover_element(info_icon)
        self.wait.until(EC.visibility_of_element_located(MainPageLocators.ACTIVE_TARIFF_TOOLTIP))

    
    @allure.step("Получить текст тултипа активного тарифа")
    def get_tooltip_text(self) -> str:
        tooltip = self.find_element(MainPageLocators.ACTIVE_TARIFF_TOOLTIP)
        return tooltip.text


    
    @allure.step("Заполнить комментарий: {comment}")
    def fill_comment(self, comment: str):
        self.input_text(MainPageLocators.COMMENT_FIELD, comment)


    @allure.step("Проверить отображение окна поиска машины")
    def is_searching_window_visible(self) -> bool:
        return self.is_element_visible(MainPageLocators.SEARCHING_WINDOW, 10)
    
    
    @allure.step("Получить заголовок окна поиска")
    def get_searching_title(self) -> str:
        return self.get_text(MainPageLocators.SEARCHING_TITLE)
    
    
    @allure.step("Проверить наличие таймера поиска")
    def is_searching_timer_present(self) -> bool:
         return self.is_element_present(MainPageLocators.SEARCHING_TIMER, 5)
    
    
    @allure.step("Дождаться окончания поиска машины")
    def wait_for_car_found(self):
        self.wait_for_text_in_element(MainPageLocators.CAR_TITLE, "приедет", 30)

    
    @allure.step("Проверить отображение окна с найденной машиной")
    def is_found_car_window_visible(self) -> bool:
        return self.is_element_visible(MainPageLocators.FOUND_CAR_WINDOW, 10)
    
    
    @allure.step("Получить номер автомобиля")
    def get_car_number(self) -> str:
        return self.get_text(MainPageLocators.CAR_NUMBER)
    
    
    @allure.step("Получить имя водителя")
    def get_driver_name(self) -> str:
        return self.get_text(MainPageLocators.DRIVER_NAME)
    
    
    @allure.step("Получить рейтинг водителя")
    def get_driver_rating(self) -> str:
        return self.get_text(MainPageLocators.DRIVER_RATING)
    
    
    @allure.step("Нажать кнопку 'Детали'")
    def click_details_button(self):
        self.click(MainPageLocators.DETAILS_BUTTON)
        self.wait.until(EC.visibility_of_element_located(MainPageLocators.ORDER_DETAILS))

    
    @allure.step("Проверить отображение блока деталей")
    def is_details_block_visible(self) -> bool:
        return self.is_element_visible(MainPageLocators.ORDER_DETAILS, 5)
    
    
    @allure.step("Получить стоимость из блока деталей")
    def get_price_from_details(self) -> str:
        price_text = self.get_text(MainPageLocators.TRIP_PRICE)
        numbers = re.findall(r'\d+', price_text)
        return numbers[0] if numbers else ""
    
    
    @allure.step("Нажать кнопку 'Отмена'")
    def click_cancel_button(self):
        self.click(MainPageLocators.CANCEL_BUTTON)

    
    @allure.step("Дождаться закрытия окна заказа")
    def wait_for_order_window_closed(self):
        self.wait_for_element_disappear(MainPageLocators.FOUND_CAR_WINDOW, 10)

    
    @allure.step("Проверить, что все типы передвижения активны")
    def are_all_travel_types_active(self) -> bool:
        active_types = self.find_elements(MainPageLocators.ACTIVE_TRAVEL_TYPES)
        return len(active_types) >= 6
    
    
    @allure.step("Получить текст блока маршрута для одинаковых адресов")
    def get_route_block_message(self) -> str:
        return self.get_text(MainPageLocators.ROUTE_BLOCK_MESSAGE)
    
    
    @allure.step("Проверить, что кнопка 'Вызвать такси' активна")
    def is_call_taxi_button_active(self) -> bool:
        button = self.wait_for_element_clickable(MainPageLocators.CALL_TAXI_BUTTON)
        return button.is_enabled()
    

    @allure.step("Проверить, что кнопка 'Забронировать' активна")
    def is_book_button_active(self) -> bool:
        button = self.wait_for_element_clickable(MainPageLocators.BOOK_BUTTON)
        return button.is_enabled()
    
    
    
    @allure.step("Получить информацию о стоимости")
    def get_price_info(self) -> str:    
        price_element = self.wait.until(EC.presence_of_element_located(MainPageLocators.PRICE_INFO))
        price_text = price_element.text
        return ''.join(filter(str.isdigit, price_text))
    
    
    @allure.step("Получить информацию о времени")
    def get_time_info(self) -> str:
        return self.get_text(MainPageLocators.TIME_INFO)
    
    
    @allure.step("Нажать кнопку 'Ввести номер и заказать'")
    def click_enter_number_and_order_button(self):
        self.click(MainPageLocators.ENTER_NUMBER_AND_ORDER_BUTTON)