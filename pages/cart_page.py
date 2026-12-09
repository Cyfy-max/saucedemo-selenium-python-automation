"""Cart page object for SauceDemo."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CartPage(BasePage):
    """Cart page interactions."""

    # Locators
    CART_ITEMS = (By.CSS_SELECTOR, '.cart_item')
    CART_ITEM_NAMES = (By.CSS_SELECTOR, '.cart_item .inventory_item_name')
    CART_ITEM_PRICES = (By.CSS_SELECTOR, '.cart_item .inventory_item_price')
    REMOVE_BUTTONS = (By.CSS_SELECTOR, '.cart_item .btn_secondary')
    CHECKOUT_BUTTON = (By.ID, 'checkout')
    CONTINUE_SHOPPING_BUTTON = (By.ID, 'continue-shopping')

    def __init__(self, driver):
        super().__init__(driver)

    def get_cart_item_count(self) -> int:
        """Get number of items in cart."""
        return len(self.find_elements(self.CART_ITEMS))

    def get_cart_item_names(self) -> list:
        """Get list of product names in cart."""
        return [elem.text for elem in self.find_elements(self.CART_ITEM_NAMES)]

    def get_cart_item_prices(self) -> list:
        """Get list of product prices in cart as floats."""
        text_prices = [elem.text for elem in self.find_elements(self.CART_ITEM_PRICES)]
        return [float(p.replace('$', '')) for p in text_prices]

    def remove_item(self, product_name: str) -> None:
        """Remove product from cart by name."""
        cart_items = self.find_elements(self.CART_ITEMS)
        for item in cart_items:
            if product_name in item.find_element(By.CSS_SELECTOR, '.inventory_item_name').text:
                item.find_element(By.CSS_SELECTOR, '.btn_secondary').click()
                self.wait_for_page_load()
                return
        raise ValueError(f'Product not in cart: {product_name}')

    def click_checkout(self) -> None:
        """Click checkout button and wait for checkout form."""
        self.click(self.CHECKOUT_BUTTON)
        self.wait.until(EC.url_contains('checkout-step-one'))
        self.wait.until(EC.visibility_of_element_located((By.ID, 'first-name')))

    def click_continue_shopping(self) -> None:
        """Click continue shopping button."""
        self.click(self.CONTINUE_SHOPPING_BUTTON)

    def is_item_in_cart(self, product_name: str) -> bool:
        """Check if specific product is in cart."""
        items = self.driver.find_elements(*self.CART_ITEM_NAMES)
        item_names = [elem.text for elem in items]
        return product_name in item_names