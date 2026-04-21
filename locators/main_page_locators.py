from selenium.webdriver.common.by import By


class MainPageLocators:
    # Поля ввода адресов
    FROM_FIELD = (By.CSS_SELECTOR, "input#from")
    TO_FIELD = (By.CSS_SELECTOR, "input#to")
    
    # Точки на карте
    START_POINT = (By.CSS_SELECTOR, "ymaps.ymaps-2-1-79-route-pin__label-0")
    END_POINT = (By.CSS_SELECTOR, "ymaps.ymaps-2-1-79-route-pin__label-1")
    
    # Виды маршрута 
    OPTIMAL_TAB = (By.XPATH, "//div[@class='modes-container']/div[@class='mode' and text()='Оптимальный']")
    FAST_TAB = (By.XPATH, "//div[@class='modes-container']//div[text()='Быстрый']")
    CUSTOM_TAB = (By.XPATH, "//div[@class='modes-container']/div[@class='mode' and text()='Свой']")
    
    # Типы передвижения 
    CAR_TYPE = (By.XPATH, "//div[@class='type']/img[contains(@src, 'car')]/..")
    TAXI_TYPE = (By.XPATH, "//div[@class='types-container']//div[contains(@class, 'type') and .//img[contains(@src, 'taxi')]]")
    DRIVE_TYPE = (By.XPATH, "//div[@class='type drive']")
    ALL_TYPES = (By.CSS_SELECTOR, ".type")
    
    # Блок информации
    PRICE_INFO = (By.CSS_SELECTOR, ".tcard.active .tcard-price")
    TIME_INFO = (By.CSS_SELECTOR, ".duration")
    ROUTE_PRICE = (By.CSS_SELECTOR, ".results-text .text")
    
    # Кнопки
    CALL_TAXI_BUTTON = (By.XPATH, "//button[contains(text(), 'Вызвать такси')]")
    BOOK_BUTTON = (By.XPATH, "//button[contains(text(), 'Забронировать')]")  # Для типа Драйв
    
    # Блок с выбором маршрута
    ROUTE_SELECTION_BLOCK = (By.CSS_SELECTOR, ".type-picker.shown")
    ROUTE_BLOCK_MESSAGE = (By.CSS_SELECTOR, ".results-text .text")
    ACTIVE_TRAVEL_TYPES = (By.CSS_SELECTOR, ".type.active")
    DISABLED_TYPES = (By.CSS_SELECTOR, ".type.disabled")
    
    # Форма заказа такси
    ORDER_FORM = (By.CSS_SELECTOR, ".tariff-picker.shown")
    
    # Тарифы такси
    WORK_TARIFF = (By.XPATH, "//div[contains(text(), 'Рабочий')]")
    SLEEPY_TARIFF = (By.XPATH, "//div[contains(text(), 'Сонный')]")
    VACATION_TARIFF = (By.XPATH, "//div[contains(text(), 'Отпускной')]")
    TALKATIVE_TARIFF = (By.XPATH, "//div[contains(text(), 'Разговорчивый')]")
    COMFORTING_TARIFF = (By.XPATH, "//div[contains(text(), 'Утешительный')]")
    GLOSSY_TARIFF = (By.XPATH, "//div[contains(text(), 'Глянцевый')]")

    # Тарифы
    ACTIVE_TARIFF = (By.CSS_SELECTOR, ".tcard.active")
    TARIFF_INFO_ICON = (By.CSS_SELECTOR, ".i-button")
    TARIFF_TOOLTIP = (By.CSS_SELECTOR, ".i-floating")
    ACTIVE_TARIFF_TOOLTIP = (By.CSS_SELECTOR, ".tcard.active .i-floating")
    
    # Иконка информации и тултип
    INFO_ICON = (By.CSS_SELECTOR, ".info-icon, [class*='info']")
    TOOLTIP = (By.CSS_SELECTOR, ".tooltip, [class*='tooltip']")
    
    # Поля формы заказа
    PHONE_FIELD = (By.CSS_SELECTOR, ".np-button .np-text")
    PAYMENT_FIELD = (By.CSS_SELECTOR, ".pp-button")
    COMMENT_FIELD = (By.CSS_SELECTOR, "input#comment")
    LAPTOP_CHECKBOX = (By.XPATH, "//span[contains(text(), 'Столик для ноутбука')]")


    # Аккордеон требований к заказу
    REQS_HEADER = (By.CSS_SELECTOR, ".reqs-header")
    REQS_BODY = (By.CSS_SELECTOR, ".reqs-body")
    LAPTOP_CHECKBOX = (By.CSS_SELECTOR, ".switch-input")
    
    # Кнопка заказа
    ENTER_NUMBER_AND_ORDER_BUTTON = (By.XPATH, "//button//span[contains(text(), 'Ввести номер и заказать')]/..")
    ORDER_BUTTON = (By.XPATH, "//button[contains(text(), 'Заказать')]")
    
    # Окно поиска машины
    SEARCHING_WINDOW = (By.CSS_SELECTOR, ".order-body")
    SEARCHING_TITLE = (By.CSS_SELECTOR, ".order-header-title")
    SEARCHING_TIMER = (By.CSS_SELECTOR, ".order-header-time")
    SEARCHING_PROGRESS = (By.CSS_SELECTOR, ".order-progress")
    
    # Окно найденной машины
    FOUND_CAR_WINDOW = (By.CSS_SELECTOR, ".order-body")
    CAR_TITLE = (By.CSS_SELECTOR, ".order-header-title")
    CAR_NUMBER = (By.CSS_SELECTOR, ".number")
    DRIVER_NAME = (By.CSS_SELECTOR, ".order-btn-group:first-child div:last-child")
    DRIVER_RATING = (By.CSS_SELECTOR, ".order-btn-rating")
    
    # Кнопки в модалках
    CANCEL_BUTTON = (By.XPATH, "//button[contains(., 'Отменить')] | //div[contains(text(), 'Отменить')]/..")
    DETAILS_BUTTON = (By.XPATH, "//button[contains(., 'Детали')] | //div[contains(text(), 'Детали')]/..")
    
    # Блок деталей
    ORDER_DETAILS = (By.CSS_SELECTOR, ".order-details")
    START_ADDRESS_DETAILS = (By.CSS_SELECTOR, ".order-details-row:first-child .o-d-h")
    END_ADDRESS_DETAILS = (By.CSS_SELECTOR, ".order-details-row:nth-child(2) .o-d-h")
    PAYMENT_DETAILS = (By.CSS_SELECTOR, ".order-details-row:nth-child(3) .o-d-h")
    TRIP_PRICE = (By.CSS_SELECTOR, ".order-details-row:last-child .o-d-sh")
    
    