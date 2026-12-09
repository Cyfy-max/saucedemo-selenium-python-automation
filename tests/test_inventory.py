"""Inventory page tests for product listing and interactions."""
import pytest

from pages.login_page import LoginPage
from pages.inventory_page import InventoryPage
from test_data.users import VALID_USERS
from test_data.checkout_data import SAMPLE_PRODUCTS


@pytest.mark.smoke
class TestInventoryPage:
    """Inventory page smoke tests."""

    def test_successful_login_navigates_to_inventory(self, driver):
        """Verify login redirects to inventory page."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        inventory_page.assert_url_contains('inventory.html')

    def test_inventory_displays_products(self, driver):
        """Verify products are displayed on inventory page."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        product_count = inventory_page.get_product_count()
        assert product_count >= 6, f'Expected at least 6 products, found {product_count}'

    def test_product_titles_are_visible(self, driver):
        """Verify product titles are displayed."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        titles = inventory_page.get_product_titles()
        assert len(titles) > 0, 'No product titles found'

    def test_product_prices_are_displayed(self, driver):
        """Verify product prices are displayed and valid."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        prices = inventory_page.get_product_prices()
        assert len(prices) > 0, 'No product prices found'
        assert all(p > 0 for p in prices), 'Found non-positive prices'


@pytest.mark.regression
class TestSortingBehavior:
    """Product sorting functionality tests."""

    def test_sort_by_name_a_z(self, driver):
        """Test sorting products by name A to Z."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        inventory_page.sort_products('Name (A to Z)')

        titles = inventory_page.get_product_titles()
        assert titles == sorted(titles), 'Products not sorted alphabetically'

    def test_sort_by_name_z_a(self, driver):
        """Test sorting products by name Z to A."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        inventory_page.sort_products('Name (Z to A)')

        titles = inventory_page.get_product_titles()
        assert titles == sorted(titles, reverse=True), 'Products not sorted reverse alphabetically'

    def test_sort_by_price_low_to_high(self, driver):
        """Test sorting products by price low to high."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        inventory_page.sort_products('Price (low to high)')

        prices = inventory_page.get_product_prices()
        assert prices == sorted(prices), 'Products not sorted by price ascending'

    def test_sort_by_price_high_to_low(self, driver):
        """Test sorting products by price high to low."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        inventory_page.sort_products('Price (high to low)')

        prices = inventory_page.get_product_prices()
        assert prices == sorted(prices, reverse=True), 'Products not sorted by price descending'


@pytest.mark.regression
class TestAddToCart:
    """Add to cart functionality tests."""

    def test_add_single_product_to_cart(self, driver):
        """Test adding a single product to cart."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        product = SAMPLE_PRODUCTS[0]
        inventory_page.add_product_to_cart(product)

        assert inventory_page.is_product_in_cart(product), f'{product} not added to cart'

    def test_add_multiple_products_to_cart(self, driver):
        """Test adding multiple products to cart."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        for product in SAMPLE_PRODUCTS[:2]:
            inventory_page.add_product_to_cart(product)

        inventory_page = InventoryPage(driver)
        for product in SAMPLE_PRODUCTS[:2]:
            assert inventory_page.is_product_in_cart(product)


@pytest.mark.negative
class TestNegativeInventory:
    """Negative test scenarios on inventory page."""

    def test_add_product_with_invalid_name_raises_error(self, driver):
        """Test adding non-existent product raises error."""
        login_page = LoginPage(driver)
        login_page.open_login_page()

        user = VALID_USERS['standard_user']
        inventory_page = login_page.login(user['username'], user['password'])

        with pytest.raises(ValueError):
            inventory_page.add_product_to_cart('Non Existent Product')