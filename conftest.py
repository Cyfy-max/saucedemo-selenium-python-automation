"""PyTest configuration and fixtures for UI test framework."""
from datetime import datetime
from pathlib import Path

import pytest
from selenium import webdriver
from selenium.webdriver.chrome.options import Options
from selenium.webdriver.firefox.options import Options as FirefoxOptions
from selenium.webdriver.edge.options import Options as EdgeOptions

from config.settings import Settings
from utils.logger import get_logger

logger = get_logger(__name__)


def pytest_addoption(parser):
    """Add custom command line options."""
    parser.addoption(
        '--browser',
        action='store',
        default='chrome',
        help='Browser to run tests: chrome, firefox, edge'
    )
    parser.addoption(
        '--headless',
        action='store',
        default='true',
        help='Run browser in headless mode: true or false'
    )
    parser.addoption(
        '--base-url',
        action='store',
        default=Settings.BASE_URL,
        help='Base URL for test application'
    )


def pytest_configure(config):
    """Configure custom markers."""
    config.addinivalue_line('markers', 'smoke: smoke test subset')
    config.addinivalue_line('markers', 'regression: regression test suite')
    config.addinivalue_line('markers', 'negative: negative validation scenarios')


def _get_screenshot(driver, test_name: str) -> str:
    """Save screenshot on failure and return path."""
    timestamp = datetime.now().strftime('%Y%m%d_%H%M%S')
    screenshot_dir = Settings.SCREENSHOTS_DIR
    screenshot_path = screenshot_dir / f'{test_name}_{timestamp}.png'

    try:
        driver.save_screenshot(str(screenshot_path))
        logger.info(f'Screenshot saved: {screenshot_path}')
    except Exception as e:
        logger.error(f'Failed to save screenshot: {e}')

    return str(screenshot_path)


@pytest.fixture
def browser_name(request):
    """Return browser name from CLI option."""
    return request.config.getoption('--browser').lower()


@pytest.fixture
def headless(request):
    """Return headless mode from CLI option."""
    return request.config.getoption('--headless').lower() == 'true'


@pytest.fixture
def base_url(request):
    """Return base URL from CLI option."""
    return request.config.getoption('--base-url')


@pytest.fixture
def driver(browser_name, headless, base_url):
    """Create and yield WebDriver instance."""
    # Update settings from CLI options
    Settings.BROWSER = browser_name
    Settings.HEADLESS = headless

    options = _get_browser_options(browser_name, headless)
    driver = _create_driver(browser_name, options)

    # Maximize window for consistent tests
    driver.set_window_size(1920, 1080)

    yield driver

    driver.quit()


def _get_browser_options(browser_name: str, headless: bool):
    """Create browser-specific options."""
    if browser_name == 'chrome':
        options = Options()
        if headless:
            options.add_argument('--headless=new')
        options.add_argument('--no-sandbox')
        options.add_argument('--disable-dev-shm-usage')
        options.add_argument('--window-size=1920,1080')
        options.add_experimental_option('excludeSwitches', ['enable-logging'])
        return options
    elif browser_name == 'firefox':
        options = FirefoxOptions()
        if headless:
            options.add_argument('-headless')
        return options
    elif browser_name == 'edge':
        options = EdgeOptions()
        if headless:
            options.add_argument('--headless=new')
        return options
    else:
        raise ValueError(f'Unsupported browser: {browser_name}')


def _create_driver(browser_name: str, options):
    """Create WebDriver instance using Selenium Manager for driver."""
    if browser_name == 'chrome':
        return webdriver.Chrome(options=options)
    elif browser_name == 'firefox':
        return webdriver.Firefox(options=options)
    elif browser_name == 'edge':
        return webdriver.Edge(options=options)
    else:
        raise ValueError(f'Unsupported browser: {browser_name}')


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Attach screenshot and current URL to HTML report on failure."""
    pytest_html = item.config.pluginmanager.getplugin('html')
    outcome = yield
    report = outcome.get_result()

    if report.when != 'call':
        report.extra = getattr(report, 'extra', [])
        return

    if pytest_html is None:
        return

    if call.excinfo is None:
        report.extra = getattr(report, 'extra', [])
        return

    driver = item.funcargs.get('driver')
    if driver is None:
        return

    try:
        current_url = driver.current_url
        test_name = item.nodeid.replace('::', '_').replace('/', '_')
        screenshot_path = _get_screenshot(driver, test_name)

        extra = getattr(report, 'extra', [])
        extra.append(pytest_html.extras.html(f'<p>Current URL: {current_url}</p>'))
        extra.append(pytest_html.extras.image(str(screenshot_path)))
        report.extra = extra
    except Exception as e:
        logger.error(f'Failed to attach failure artifacts: {e}')