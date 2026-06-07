import pytest
from selenium import webdriver
from selenium.webdriver.edge.service import Service
from webdriver_manager.microsoft import EdgeChromiumDriverManager

# Фикстура для инициализации WebDriver (Edge).
@pytest.fixture
def browser():
    # создаём драйвер Edge и автоматически подтягиваем нужную версию WebDriver
    driver = webdriver.Edge(
        service=Service(
            EdgeChromiumDriverManager().install()
        )
    )
    # возвращаем драйвер в тест
    yield driver
    # после выполнения теста закрываем браузер
    driver.quit()