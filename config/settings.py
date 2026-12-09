"""Environment-aware configuration for UI test framework."""
import os
from pathlib import Path
from dotenv import load_dotenv

# Load .env file if it exists
env_path = Path(__file__).parent.parent / '.env'
if env_path.exists():
    load_dotenv(dotenv_path=env_path)

class Settings:
    """Centralized configuration with environment variable overrides."""

    # Core endpoints and URLs
    BASE_URL = os.getenv('BASE_URL', 'https://www.saucedemo.com')

    # Browser configuration
    BROWSER = os.getenv('BROWSER', 'chrome').lower()
    HEADLESS = os.getenv('HEADLESS', 'true').lower() == 'true'

    # Wait times
    EXPLICIT_WAIT = int(os.getenv('EXPLICIT_WAIT', '20'))
    PAGE_LOAD_TIMEOUT = int(os.getenv('PAGE_LOAD_TIMEOUT', '30'))

    # Report and artifact paths
    REPORTS_DIR = Path(__file__).parent.parent / 'reports'
    SCREENSHOTS_DIR = Path(__file__).parent.parent / 'screenshots'
    LOGS_DIR = Path(__file__).parent.parent / 'logs'

    # Ensure directories exist
    REPORTS_DIR.mkdir(exist_ok=True)
    SCREENSHOTS_DIR.mkdir(exist_ok=True)
    LOGS_DIR.mkdir(exist_ok=True)

    @classmethod
    def get_browser_options(cls):
        """Return browser-specific options based on configuration."""
        options = {}
        if cls.BROWSER == 'chrome':
            options = {
                'args': ['--headless=new'] if cls.HEADLESS else [],
                'prefs': {
                    'profile.default_content_setting_values': {
                        'notifications': 2,
                        'popups': 2
                    }
                }
            }
        elif cls.BROWSER == 'firefox':
            options = {
                'args': ['-headless'] if cls.HEADLESS else [],
            }
        elif cls.BROWSER == 'edge':
            options = {
                'args': ['--headless=new'] if cls.HEADLESS else [],
            }
        return options

    @classmethod
    def is_valid_browser(cls) -> bool:
        """Check if configured browser is supported."""
        return cls.BROWSER in ('chrome', 'firefox', 'edge')