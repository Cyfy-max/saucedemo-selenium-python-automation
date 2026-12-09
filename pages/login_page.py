"""Login page object for SauceDemo."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.inventory_page import InventoryPage


class LoginPage(BasePage):
    """Login page interactions."""

    # Locators as class-level tuples
    USERNAME_INPUT = (By.ID, 'user-name')
    PASSWORD_INPUT = (By.ID, 'password')
    LOGIN_BUTTON = (By.ID, 'login-button')
    ERROR_MESSAGE = (By.CSS_SELECTOR, 'h3[data-test="error"]')

    def __init__(self, driver):
        super().__init__(driver)

    def open_login_page(self) -> None:
        """Navigate to login page."""
        from config.settings import Settings
        self.driver.get(Settings.BASE_URL)
        self.wait_for_page_load()

    def login(self, username: str, password: str):
        """Perform login. Returns InventoryPage if successful."""
        self.safe_type(self.USERNAME_INPUT, username)
        self.safe_type(self.PASSWORD_INPUT, password)
        self.click(self.LOGIN_BUTTON)
        return InventoryPage(self.driver)

    def get_error_message(self) -> str:
        """Get error message text after failed login."""
        return self.get_text(self.ERROR_MESSAGE)

    def is_error_displayed(self) -> bool:
        """Check if error message is visible."""
        return self.is_element_visible(self.ERROR_MESSAGE, timeout=5)