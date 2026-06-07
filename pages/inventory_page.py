from selenium.webdriver.common.by import By
from pages.base_page import BasePage

# Page Object страницы каталога товаров
class InventoryPage(BasePage):
    # Кнопка добавления конкретного товара
    ADD_BACKPACK = (
        By.ID,
        "add-to-cart-sauce-labs-backpack"
    )
    # Иконка корзины
    CART = (
        By.CLASS_NAME,
        "shopping_cart_link"
    )
    # Добавляет товар 'Sauce Labs Backpack' в корзину
    def add_backpack(self):
        self.click(self.ADD_BACKPACK)
    # Переходит в корзину
    def open_cart(self):
        self.click(self.CART)