# Автотесты для сервиса Ez-Route

Автотесты на Python + Selenium для учебного сервиса Яндекс.Маршруты https://ez-route.stand.praktikum-services.ru/.


# Установка

# Клонировать репозиторий
```
git clone <repository-url>
```

# Установить зависимости
```
pip install -r requirements.txt
```

# Запуск тестов

## Запустить все тесты
```
pytest tests/ -v
```

## Запустить конкретный тест
```
pytest tests/test_route_drawing.py -v
```

## Запустить с Allure отчетом
```
pytest tests/ --alluredir=allure-results
```
```
allure serve allure-results
```

# Структура проекта 

├── tests/              # Тесты
├── pages/              # Page Object модели
├── locators/           # Локаторы элементов
├── utils/              # Утилиты (генераторы, урлы, константы)
├── conftest.py         # Фикстуры
└── requirements.txt    # Зависимости


# Известные баги
Некоторые тесты помечены @pytest.mark.xfail из-за известных багов в сервисе:

- AAA-001: Перепутаны описания тарифов

- AAA-002: Неполное сообщение при одинаковых адресах

- AAA-003: Окно заказа не закрывается по кнопке Отмена# Sprint_10
