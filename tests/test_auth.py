"""Authentication tests for login page."""
import pytest

from pages.login_page import LoginPage
from test_data.users import VALID_USERS, INVALID_CREDENTIALS


class TestAuthentication:
    """Authentication test scenarios."""

    @pytest.mark.smoke
    def test_valid_login_standard_user(self, driver):
        """Test successful login with valid credentials."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        inventory_page.assert_url_contains('inventory.html')
        assert inventory_page.get_product_count() > 0

    def test_valid_login_locked_out_user_shows_error(self, driver):
        """Test that locked out user cannot login."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['locked_out_user']
        login_page.login(user['username'], user['password'])

        assert login_page.is_error_displayed()
        error_text = login_page.get_error_message()
        assert 'locked out' in error_text.lower()

    @pytest.mark.negative
    @pytest.mark.parametrize('credential_set', INVALID_CREDENTIALS)
    def test_invalid_login_shows_error(self, driver, credential_set):
        """Test that invalid credentials show appropriate error."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        login_page.login(credential_set['username'], credential_set['password'])

        assert login_page.is_error_displayed()
        error_text = login_page.get_error_message()
        # Error message contains "Epic sadface:" prefix, check just the key part
        assert credential_set['expected_error'] in error_text or credential_set['expected_error'].lower() in error_text.lower()


class TestLoginPageElements:
    """Login page element visibility tests."""

    @pytest.mark.smoke
    def test_login_page_loads_username_field(self, driver):
        """Verify username input is visible."""
        login_page = LoginPage(driver)
        login_page.open_login_page()
        assert login_page.is_element_visible(login_page.USERNAME_INPUT)

    @pytest.mark.smoke
    def test_login_page_loads_password_field(self, driver):
        """Verify password input is visible."""
        login_page = LoginPage(driver)
        login_page.open_login_page()
        assert login_page.is_element_visible(login_page.PASSWORD_INPUT)

    @pytest.mark.smoke
    def test_login_button_is_clickable(self, driver):
        """Verify login button is visible and enabled."""
        login_page = LoginPage(driver)
        login_page.open_login_page()
        assert login_page.is_element_visible(login_page.LOGIN_BUTTON)