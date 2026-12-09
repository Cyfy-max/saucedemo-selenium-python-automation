"""Checkout page objects for SauceDemo."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


class CheckoutInfoPage(BasePage):
    """Checkout info (shipping details) page."""

    # Locators using placeholder attributes (more stable than IDs)
    FIRST_NAME_INPUT = (By.CSS_SELECTOR, 'input[placeholder="First Name"]')
    LAST_NAME_INPUT = (By.CSS_SELECTOR, 'input[placeholder="Last Name"]')
    ZIP_CODE_INPUT = (By.CSS_SELECTOR, 'input[placeholder="Zip/Postal Code"]')
    CONTINUE_BUTTON = (By.ID, 'continue')
    ERROR_MESSAGE = (By.CSS_SELECTOR, 'h3[data-test="error"]')

    def __init__(self, driver):
        super().__init__(driver)

    def fill_info(self, first_name: str, last_name: str, zip_code: str) -> None:
        """Fill checkout information."""
        first = self.driver.find_element(*self.FIRST_NAME_INPUT)
        first.clear()
        first.send_keys(first_name)

        last = self.driver.find_element(*self.LAST_NAME_INPUT)
        last.clear()
        last.send_keys(last_name)

        zipc = self.driver.find_element(*self.ZIP_CODE_INPUT)
        zipc.clear()
        zipc.send_keys(zip_code)

    def click_continue(self) -> 'CheckoutOverviewPage':
        """Continue to checkout overview."""
        self.click(self.CONTINUE_BUTTON)
        return CheckoutOverviewPage(self.driver)

    def get_error_message(self) -> str:
        """Get error message text."""
        return self.get_text(self.ERROR_MESSAGE)


class CheckoutOverviewPage(BasePage):
    """Checkout overview / confirmation page."""

    # Locators
    ITEM_TOTAL = (By.CSS_SELECTOR, '.summary_subtotal_label')
    TAX_AMOUNT = (By.CSS_SELECTOR, '.summary_tax_label')
    TOTAL_AMOUNT = (By.CSS_SELECTOR, '.summary_total_label')
    FINISH_BUTTON = (By.ID, 'finish')
    CANCEL_BUTTON = (By.ID, 'cancel')

    def __init__(self, driver):
        super().__init__(driver)

    def get_item_total(self) -> float:
        """Get item total as float."""
        text = self.get_text(self.ITEM_TOTAL)
        return float(text.split('$')[-1])

    def get_tax_amount(self) -> float:
        """Get tax amount as float."""
        text = self.get_text(self.TAX_AMOUNT)
        return float(text.split('$')[-1])

    def get_total_amount(self) -> float:
        """Get grand total as float."""
        text = self.get_text(self.TOTAL_AMOUNT)
        return float(text.split('$')[-1])

    def click_finish(self) -> 'CheckoutCompletePage':
        """Complete checkout."""
        self.click(self.FINISH_BUTTON)
        return CheckoutCompletePage(self.driver)

    def click_cancel(self) -> None:
        """Cancel checkout."""
        cancel_btn = self.wait.until(EC.element_to_be_clickable(self.CANCEL_BUTTON))
        cancel_btn.click()
        self.wait_for_page_load()


class CheckoutCompletePage(BasePage):
    """Checkout complete / confirmation page."""

    # Locators
    COMPLETE_TITLE = (By.CSS_SELECTOR, '.complete-header')
    COMPLETE_MESSAGE = (By.CSS_SELECTOR, '.complete-text')
    BACK_BUTTON = (By.ID, 'back-to-products')

    def __init__(self, driver):
        super().__init__(driver)

    def get_complete_message(self) -> str:
        """Get completion message text."""
        return self.get_text(self.COMPLETE_MESSAGE)

    def click_back_to_products(self) -> 'InventoryPage':
        """Return to inventory page."""
        self.click(self.BACK_BUTTON)
        from pages.inventory_page import InventoryPage
        return InventoryPage(self.driver)