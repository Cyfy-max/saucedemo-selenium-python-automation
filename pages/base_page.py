"""Base page object with explicit waits and common operations."""
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.remote.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from config.settings import Settings
from utils.logger import get_logger

logger = get_logger(__name__)


class BasePage:
    """Base class for all page objects. Encapsulates common Selenium operations."""

    def __init__(self, driver: WebDriver):
        self.driver = driver
        self.wait = WebDriverWait(driver, Settings.EXPLICIT_WAIT)

    def find_element(self, locator: tuple) -> WebElement:
        """Find element with explicit wait for visibility."""
        try:
            return self.wait.until(EC.visibility_of_element_located(locator))
        except TimeoutException:
            raise TimeoutException(f'Element not visible after {Settings.EXPLICIT_WAIT}s: {locator}')

    def find_elements(self, locator: tuple) -> list:
        """Find all matching elements with explicit wait."""
        try:
            self.wait.until(EC.presence_of_all_elements_located(locator))
            return self.driver.find_elements(*locator)
        except TimeoutException:
            raise TimeoutException(f'Elements not found after {Settings.EXPLICIT_WAIT}s: {locator}')

    def click(self, locator: tuple) -> None:
        """Click element with explicit wait for clickability."""
        try:
            element = self.wait.until(EC.element_to_be_clickable(locator))
            element.click()
        except TimeoutException:
            raise TimeoutException(f'Element not clickable after {Settings.EXPLICIT_WAIT}s: {locator}')

    def safe_type(self, locator: tuple, text: str) -> None:
        """Clear field and type text with explicit wait."""
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            element.clear()
            element.send_keys(text)
        except TimeoutException:
            raise TimeoutException(f'Element not visible for typing after {Settings.EXPLICIT_WAIT}s: {locator}')

    def get_text(self, locator: tuple) -> str:
        """Get element text with explicit wait."""
        try:
            element = self.wait.until(EC.visibility_of_element_located(locator))
            return element.text
        except TimeoutException:
            raise TimeoutException(f'Element not visible for text extraction after {Settings.EXPLICIT_WAIT}s: {locator}')

    def is_element_visible(self, locator: tuple, timeout: int = None) -> bool:
        """Check if element is visible within timeout. Returns False if not found."""
        try:
            wait = WebDriverWait(self.driver, timeout or Settings.EXPLICIT_WAIT)
            wait.until(EC.visibility_of_element_located(locator))
            return True
        except TimeoutException:
            return False

    def assert_url_contains(self, expected_fragment: str) -> None:
        """Assert current URL contains expected fragment."""
        try:
            self.wait.until(EC.url_contains(expected_fragment))
        except TimeoutException:
            actual_url = self.driver.current_url
            raise AssertionError(f'URL does not contain "{expected_fragment}". Current URL: {actual_url}')

    def assert_url_equals(self, expected_url: str) -> None:
        """Assert current URL equals expected URL."""
        try:
            self.wait.until(EC.url_to_be(expected_url))
        except TimeoutException:
            actual_url = self.driver.current_url
            raise AssertionError(f'URL mismatch. Expected: {expected_url}, Actual: {actual_url}')

    def wait_for_page_load(self) -> None:
        """Wait for document ready state."""
        self.wait.until(
            lambda driver: driver.execute_script('return document.readyState') == 'complete'
        )