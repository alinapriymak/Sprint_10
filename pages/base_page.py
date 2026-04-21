from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.common.action_chains import ActionChains
from selenium.common.exceptions import TimeoutException


class BasePage:
    def __init__(self, driver):
        self.driver = driver
        self.wait = WebDriverWait(driver, 30, poll_frequency=0.5)
    
    def find_element(self, locator, timeout=15) -> WebElement:
        """Поиск элемента с ожиданием"""
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_element_located(locator)
        )
    
    def wait_for_element_clickable(self, locator, timeout=15) -> WebElement:
        """Ожидание кликабельности элемента"""
        return WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
    
    def find_elements(self, locator, timeout=15):
        """Поиск нескольких элементов"""
        return WebDriverWait(self.driver, timeout).until(
            EC.presence_of_all_elements_located(locator)
        )
    
    def click(self, locator, timeout=15):
        """Клик по элементу"""
        element = self.wait_for_element_clickable(locator, timeout)
        self.driver.execute_script("arguments[0].scrollIntoView(true);", element)
        element.click()
    
    def input_text(self, locator, text, timeout=15):
        """Ввод текста в поле"""
        element = self.wait_for_element_clickable(locator, timeout)
        element.clear()
        element.send_keys(text)
    
    def get_text(self, locator, timeout=15) -> str:
        """Получение текста элемента"""
        return self.find_element(locator, timeout).text
    
    def is_element_visible(self, locator, timeout=10) -> bool:
        """Проверка видимости элемента"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.visibility_of_element_located(locator)
            )
            return True
        except TimeoutException:
            return False
    
    def is_element_present(self, locator, timeout=5) -> bool:
        """Проверка наличия элемента в DOM"""
        try:
            self.find_element(locator, timeout)
            return True
        except TimeoutException:
            return False
    
    def hover(self, locator):
        """Наведение курсора на элемент по локатору"""
        element = self.find_element(locator)
        action = ActionChains(self.driver).move_to_element(element)
        action.perform()
    
    def wait_for_element_disappear(self, locator, timeout=15):
        """Ожидание исчезновения элемента"""
        try:
            WebDriverWait(self.driver, timeout).until(
                EC.invisibility_of_element_located(locator)
            )
        except TimeoutException:
            pass
    
    def wait_for_text_in_element(self, locator, text, timeout=15):
        """Ожидание появления текста в элементе"""
        WebDriverWait(self.driver, timeout).until(
            EC.text_to_be_present_in_element(locator, text)
        )
    
    def wait_for_element_has_text(self, locator, timeout=15):
        """Ожидание, что элемент не пустой"""
        WebDriverWait(self.driver, timeout).until(
            lambda d: len(d.find_element(*locator).text) > 0
        )

    def hover(self, locator):
        element = self.find_element(locator)
        action = ActionChains(self.driver).move_to_element(element)
        action.perform()

    def hover_element(self, element: WebElement):
        action = ActionChains(self.driver).move_to_element(element)
        action.perform()