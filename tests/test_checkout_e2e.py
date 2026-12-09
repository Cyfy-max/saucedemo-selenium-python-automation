"""End-to-end checkout flow tests."""
import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutInfoPage, CheckoutOverviewPage, CheckoutCompletePage
from test_data.users import VALID_USERS
from test_data.checkout_data import CHECKOUT_PAYLOADS, INVALID_CHECKOUT_PAYLOADS, SAMPLE_PRODUCTS


@pytest.mark.regression
class TestCartStatePersistence:
    """Test cart persistence across navigation."""

    def test_cart_persists_after_page_refresh(self, driver):
        """Verify cart items remain after page refresh."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        product = SAMPLE_PRODUCTS[0]
        inventory_page.add_product_to_cart(product)

        # Navigate to cart
        driver.get('https://www.saucedemo.com/cart.html')

        cart_page = CartPage(driver)
        item_names = cart_page.get_cart_item_names()

        assert product in item_names, f'Cart lost {product} after refresh'

    def test_cart_count_updates_correctly(self, driver):
        """Test cart badge updates when items added."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        # Add two products
        for product in SAMPLE_PRODUCTS[:2]:
            inventory_page.add_product_to_cart(product)

        # Navigate to cart
        driver.get('https://www.saucedemo.com/cart.html')

        cart_page = CartPage(driver)
        assert cart_page.get_cart_item_count() == 2

    def test_remove_item_from_cart(self, driver):
        """Test removing item from cart."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        product = SAMPLE_PRODUCTS[0]
        inventory_page.add_product_to_cart(product)

        # Navigate to cart
        driver.get('https://www.saucedemo.com/cart.html')

        cart_page = CartPage(driver)
        cart_page.remove_item(product)

        assert not cart_page.is_item_in_cart(product)


@pytest.mark.regression
class TestCheckoutFlow:
    """End-to-end checkout scenarios."""

    def test_successful_checkout_with_valid_info(self, driver):
        """Test complete checkout flow with valid information."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        # Add product and navigate to cart
        product = SAMPLE_PRODUCTS[0]
        inventory_page.add_product_to_cart(product)
        driver.get('https://www.saucedemo.com/cart.html')

        # Click checkout
        cart_page = CartPage(driver)
        cart_page.click_checkout()

        # Fill checkout info
        checkout_info = CheckoutInfoPage(driver)
        payload = CHECKOUT_PAYLOADS[0]
        checkout_info.fill_info(
            payload['first_name'],
            payload['last_name'],
            payload['zip_code']
        )

        overview_page = checkout_info.click_continue()

        # Verify overview page
        assert overview_page.get_item_total() > 0

        # Complete checkout
        complete_page = overview_page.click_finish()
        complete_message = complete_page.get_complete_message()
        assert 'ORDER' in complete_message.upper() or 'DISPATCHED' in complete_message.upper()

    def test_checkout_displays_order_total(self, driver):
        """Test checkout overview shows correct order total."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        product = SAMPLE_PRODUCTS[0]
        inventory_page.add_product_to_cart(product)
        driver.get('https://www.saucedemo.com/cart.html')

        cart_page = CartPage(driver)
        cart_page.click_checkout()

        checkout_info = CheckoutInfoPage(driver)
        payload = CHECKOUT_PAYLOADS[1]
        checkout_info.fill_info(
            payload['first_name'],
            payload['last_name'],
            payload['zip_code']
        )

        overview_page = checkout_info.click_continue()

        item_total = overview_page.get_item_total()
        tax = overview_page.get_tax_amount()
        total = overview_page.get_total_amount()

        assert total > item_total, 'Grand total should be greater than item total'
        assert tax >= 0, 'Tax should be non-negative'

    def test_cancel_checkout_returns_to_cart(self, driver):
        """Test canceling checkout returns to cart."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        product = SAMPLE_PRODUCTS[0]
        inventory_page.add_product_to_cart(product)
        driver.get('https://www.saucedemo.com/cart.html')

        cart_page = CartPage(driver)
        cart_page.click_checkout()

        checkout_info = CheckoutInfoPage(driver)
        payload = CHECKOUT_PAYLOADS[0]
        checkout_info.fill_info(
            payload['first_name'],
            payload['last_name'],
            payload['zip_code']
        )

        overview_page = checkout_info.click_continue()
        overview_page.click_cancel()

        # Should be back on cart page
        driver.get('https://www.saucedemo.com/cart.html')
        cart_page = CartPage(driver)
        assert cart_page.is_item_in_cart(product)


@pytest.mark.negative
class TestCheckoutValidation:
    """Negative checkout validation scenarios."""

    @pytest.mark.parametrize('payload', INVALID_CHECKOUT_PAYLOADS)
    def test_checkout_requires_first_name(self, driver, payload):
        """Test checkout form requires first name."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        product = SAMPLE_PRODUCTS[0]
        inventory_page.add_product_to_cart(product)
        driver.get('https://www.saucedemo.com/cart.html')

        cart_page = CartPage(driver)
        cart_page.click_checkout()

        checkout_info = CheckoutInfoPage(driver)
        checkout_info.fill_info(
            payload['first_name'],
            payload['last_name'],
            payload['zip_code']
        )

        checkout_info.click_continue()

        # Should still be on info page with error
        assert checkout_info.is_element_visible(checkout_info.FIRST_NAME_INPUT)
        assert payload['expected_error'] in checkout_info.get_error_message()