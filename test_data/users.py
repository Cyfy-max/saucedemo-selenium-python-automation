"""User credentials for test scenarios."""

# Valid user credentials
VALID_USERS = {
    'standard_user': {
        'username': 'standard_user',
        'password': 'secret_sauce',
        'locked': False
    },
    'locked_out_user': {
        'username': 'locked_out_user',
        'password': 'secret_sauce',
        'locked': True
    },
    'problem_user': {
        'username': 'problem_user',
        'password': 'secret_sauce',
        'locked': False
    },
    'performance_glitch_user': {
        'username': 'performance_glitch_user',
        'password': 'secret_sauce',
        'locked': False
    }
}

# Invalid credentials for negative testing
INVALID_CREDENTIALS = [
    {
        'username': '',
        'password': 'secret_sauce',
        'expected_error': 'Username is required'
    },
    {
        'username': 'standard_user',
        'password': '',
        'expected_error': 'Password is required'
    },
    {
        'username': 'wrong_user',
        'password': 'wrong_password',
        'expected_error': 'Username and password do not match any user in this service'
    }
]

def get_valid_user(username_key: str = 'standard_user') -> dict:
    """Get valid user credentials by key."""
    return VALID_USERS.get(username_key, VALID_USERS['standard_user'])

def get_locked_user() -> dict:
    """Get locked out user credentials."""
    return VALID_USERS['locked_out_user']