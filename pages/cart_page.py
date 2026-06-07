from selenium.webdriver.common.by import By
from pages.base_page import BasePage

# Page Object страницы корзины
class CartPage(BasePage):
    # Локатор всех названий товаров в корзине
    ITEMS = (
        By.CLASS_NAME,
        "inventory_item_name"
    )
    # Возвращает список названий товаров в корзине
    def get_items(self):
        elements = self.finds(self.ITEMS)
        return [element.text for element in elements]