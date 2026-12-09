"""Inventory page object for SauceDemo."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.cart_page import CartPage


class InventoryPage(BasePage):
    """Inventory page interactions."""

    # Locators - corrected for current SauceDemo site
    PRODUCT_TITLES = (By.CSS_SELECTOR, '.inventory_item_name')
    PRODUCT_PRICES = (By.CSS_SELECTOR, '.inventory_item_price')
    PRODUCT_ROWS = (By.CSS_SELECTOR, '.inventory_item')
    ADD_TO_CART_BUTTONS = (By.CSS_SELECTOR, '.inventory_item .btn_inventory')
    SORT_DROPDOWN = (By.CLASS_NAME, 'product_sort_container')
    CART_LINK = (By.CLASS_NAME, 'shopping_cart_link')

    def __init__(self, driver):
        super().__init__(driver)

    def get_product_count(self) -> int:
        """Get total number of products displayed."""
        return len(self.find_elements(self.PRODUCT_TITLES))

    def get_product_titles(self) -> list:
        """Get list of all product titles."""
        return [elem.text for elem in self.find_elements(self.PRODUCT_TITLES)]

    def get_product_prices(self) -> list:
        """Get list of all product prices as floats."""
        text_prices = [elem.text for elem in self.find_elements(self.PRODUCT_PRICES)]
        return [float(p.replace('$', '')) for p in text_prices]

    def add_product_to_cart(self, product_name: str) -> None:
        """Add specific product to cart by name."""
        product_rows = self.find_elements(self.PRODUCT_ROWS)
        for row in product_rows:
            if product_name in row.find_element(By.CSS_SELECTOR, '.inventory_item_name').text:
                row.find_element(By.CSS_SELECTOR, '.btn_inventory').click()
                return
        raise ValueError(f'Product not found: {product_name}')

    def is_product_in_cart(self, product_name: str) -> bool:
        """Check if product has been added to cart."""
        # Check if Add to Cart button changed to Remove
        product_rows = self.driver.find_elements(*self.PRODUCT_ROWS)
        for row in product_rows:
            try:
                if product_name in row.find_element(By.CSS_SELECTOR, '.inventory_item_name').text:
                    btn = row.find_element(By.CSS_SELECTOR, '.btn_inventory')
                    # Button shows "Remove" when item is in cart
                    return btn.text == 'Remove'
            except:
                pass
        return False

    def open_cart(self) -> CartPage:
        """Navigate to cart page."""
        self.click(self.CART_LINK)
        return CartPage(self.driver)

    def sort_products(self, option: str) -> None:
        """Sort products by given option (name, price)."""
        from selenium.webdriver.support.ui import Select
        select = Select(self.find_element(self.SORT_DROPDOWN))
        select.select_by_visible_text(option)