"""Checkout test data for parameterized scenarios."""

# Valid checkout payloads
CHECKOUT_PAYLOADS = [
    {
        'first_name': 'John',
        'last_name': 'Doe',
        'zip_code': '10001'
    },
    {
        'first_name': 'Jane',
        'last_name': 'Smith',
        'zip_code': '20205'
    },
    {
        'first_name': 'Michael',
        'last_name': 'Johnson',
        'zip_code': '30309'
    }
]

# Invalid checkout payloads for negative testing
INVALID_CHECKOUT_PAYLOADS = [
    {
        'first_name': '',
        'last_name': 'Doe',
        'zip_code': '10001',
        'expected_error': 'First Name is required'
    },
    {
        'first_name': 'John',
        'last_name': '',
        'zip_code': '10001',
        'expected_error': 'Last Name is required'
    },
    {
        'first_name': 'John',
        'last_name': 'Doe',
        'zip_code': '',
        'expected_error': 'Postal Code is required'
    }
]

# Products for cart scenarios
SAMPLE_PRODUCTS = [
    'Sauce Labs Backpack',
    'Sauce Labs Bike Light',
    'Sauce Labs Bolt T-Shirt',
    'Sauce Labs Fleece Jacket'
]