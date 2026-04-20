import allure
from utils.constants import Addresses


@allure.feature("Отрисовка маршрута")
class TestRouteDrawing:
    
    @allure.title("Проверка отображения точек начала и конца маршрута")
    def test_points_displayed_on_map(self, main_page):
        with allure.step("Ввести адрес 'Откуда'"):
            main_page.set_from_address(Addresses.ADDRESS_1)
        
        with allure.step("Ввести адрес 'Куда'"):
            main_page.set_to_address(Addresses.ADDRESS_2)
        
        with allure.step("Проверить наличие точки начала маршрута"):
            assert main_page.is_start_point_present()
        
        with allure.step("Проверить наличие точки конца маршрута"):
            assert main_page.is_end_point_present()