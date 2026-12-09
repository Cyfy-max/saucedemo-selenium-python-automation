# Python + Selenium 4 + PyTest UI Test Automation Framework

UI test automation framework for [saucedemo.com](https://www.saucedemo.com) built with Python 3.9+, Selenium 4, and PyTest. Demonstrates Page Object Model (POM), explicit waits, parallel execution, and CI/CD integration.

## Project Structure

```
.
├── config/
│   └── settings.py          # Environment-aware configuration (BASE_URL, BROWSER, HEADLESS, etc.)
├── pages/
│   ├── base_page.py         # BasePage with explicit WebDriverWait + expected_conditions
│   ├── login_page.py        # Login page object
│   ├── inventory_page.py    # Product catalog and sorting
│   ├── cart_page.py         # Shopping cart interactions
│   └── checkout_page.py     # Checkout flow (info, overview, complete)
├── test_data/
│   ├── users.py             # Valid/locked/invalid credentials
│   └── checkout_data.py     # Checkout payloads for parameterized tests
├── tests/
│   ├── test_auth.py         # Login/logout, negative validation
│   ├── test_inventory.py    # Product display, sorting, add-to-cart
│   └── test_checkout_e2e.py # End-to-end checkout flow
├── utils/
│   └── logger.py            # Structured logging to logs/ and console
├── conftest.py              # PyTest fixtures, CLI options, failure artifacts
├── pytest.ini               # Markers, test discovery, log configuration
├── requirements.txt         # Frozen dependencies
└── .github/workflows/       # GitHub Actions CI/CD
```

## Setup

```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Copy environment configuration
cp .env.example .env
```

## Configuration

Edit `.env` or use CLI flags to override:

| Variable | Default | Description |
|----------|---------|-------------|
| `BASE_URL` | `https://www.saucedemo.com` | Application under test |
| `BROWSER` | `chrome` | Browser: `chrome`, `firefox`, `edge` |
| `HEADLESS` | `true` | Run browser in headless mode |
| `EXPLICIT_WAIT` | `20` | Explicit wait timeout (seconds) |
| `PAGE_LOAD_TIMEOUT` | `30` | Page load timeout (seconds) |

CLI flags override `.env` values:

```bash
pytest --browser=firefox --headless=false --base-url=https://staging.example.com
```

## Running Tests

```bash
# Run all tests
pytest

# Run specific test file
pytest tests/test_auth.py

# Run by marker
pytest -m smoke           # Smoke tests only
pytest -m regression      # Full regression suite
pytest -m negative        # Negative validation scenarios

# Run in parallel (requires pytest-xdist)
pytest -n auto            # Auto-detect CPU count
pytest -n 3               # Use 3 workers

# Generate HTML report
pytest --html=reports/report.html --self-contained-html

# Verbose output with live logs
pytest -v -s
```

## Test Coverage

- **Authentication**: Valid login, locked-out user, invalid credentials, missing fields
- **Inventory**: Product display, sorting (name A-Z/Z-A, price low-high/high-low), add/remove from cart
- **Cart**: State persistence, item removal, cart count updates
- **Checkout**: End-to-end flow, order totals, cancel checkout, form validation

## Design Decisions

### Explicit Waits (No `time.sleep`)
All page interactions use `WebDriverWait` with `expected_conditions`. This eliminates flaky tests caused by arbitrary sleep durations and ensures tests wait only as long as necessary for elements to become visible/clickable.

### Page Object Model (POM)
Each page is encapsulated as a class with:
- Class-level locator tuples (e.g., `USERNAME_INPUT = (By.ID, 'user-name')`)
- Methods returning domain values or the next Page Object (fluent navigation)
- No test logic in page objects—assertions live in test classes

### Failure Artifacts
On test failure, `pytest_runtest_makereport` hook captures:
- Timestamped PNG screenshot (`screenshots/`)
- Current page URL
- Both attached to pytest-html report

### Parallel-Safe Tests
Each test gets an isolated WebDriver instance via `driver` fixture. Tests are atomic with no shared state, compatible with `pytest -n auto`.

## CI/CD

GitHub Actions workflow (`.github/workflows/ui-tests.yml`) runs on push/PR:
- Headless Chrome tests in parallel
- Uploads HTML report and failure screenshots as workflow artifacts
- Matrix strategy for cross-browser testing (currently Chrome only)

## Notes

- Selenium Manager (built into Selenium 4) handles driver binaries automatically—no manual driver downloads needed.
- Logs are written to `logs/test_run_<timestamp>.log` for each test run.
- Screenshots and reports are excluded via `.gitignore`.
