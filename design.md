# Architecture & Design Document

## Table of Contents
1. [Test Automation Architecture](#test-automation-architecture)
2. [Infrastructure Diagram](#infrastructure-diagram)
3. [CI/CD Integration](#cicd-integration)
4. [Design Patterns](#design-patterns)
5. [Data Flow](#data-flow)
6. [Configuration Management](#configuration-management)
7. [Error Handling Strategy](#error-handling-strategy)
8. [Key Architectural Decisions](#key-architectural-decisions)

---

## Test Automation Architecture

### High-Level Overview

```
┌─────────────────────────────────────────────────────────────┐
│                    Test Execution Layer                      │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐            │
│  │  pytest    │  │  fixtures  │  │   tests    │            │
│  └────────────┘  └────────────┘  └────────────┘            │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                    Page Object Layer                         │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐            │
│  │ HomePage   │  │ ResultsPage│  │  CartPage  │            │
│  └────────────┘  └────────────┘  └────────────┘            │
│  ┌────────────┐  ┌────────────┐                             │
│  │CheckoutPage│  │ProductCard │                             │
│  └────────────┘  └────────────┘                             │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                   Abstraction Layer                          │
│  ┌────────────────────────┐  ┌────────────────────────┐    │
│  │      UIDriver          │  │      UIElement         │    │
│  │  ┌──────────────────┐  │  │  ┌──────────────────┐  │    │
│  │  │ by_css()         │  │  │  │ click()          │  │    │
│  │  │ by_text()        │  │  │  │ fill()           │  │    │
│  │  │ by_role()        │  │  │  │ text()           │  │    │
│  │  │ by_label()       │  │  │  │ is_visible()     │  │    │
│  │  └──────────────────┘  │  │  │ click_if_visible │  │    │
│  │                        │  │  └──────────────────┘  │    │
│  └────────────────────────┘  └────────────────────────┘    │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                   Playwright Layer                           │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐            │
│  │   Page     │  │  Locator   │  │  Browser   │            │
│  └────────────┘  └────────────┘  └────────────┘            │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                 Shufersal Online Website                     │
│              https://www.shufersal.co.il/online/            │
└─────────────────────────────────────────────────────────────┘
```

---

## Infrastructure Diagram

### Component Interaction Flow

```
┌─────────────────────────────────────────────────────────────┐
│                     CODE REPOSITORY                          │
│                                                              │
│  ┌────────────┐  ┌────────────┐  ┌────────────┐           │
│  │   Tests    │  │   Pages    │  │   Config   │           │
│  └────────────┘  └────────────┘  └────────────┘           │
│  ┌────────────┐  ┌────────────┐                            │
│  │    Core    │  │  Fixtures  │                            │
│  └────────────┘  └────────────┘                            │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                    TEST EXECUTION                            │
│                                                              │
│  pytest discovers and runs tests                            │
│    │                                                         │
│    ├─→ Loads conftest.py                                    │
│    ├─→ Initializes fixtures                                 │
│    ├─→ Creates browser instance                             │
│    ├─→ Creates page objects                                 │
│    └─→ Executes test methods                                │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                  BROWSER AUTOMATION                          │
│                                                              │
│  Playwright controls Chromium browser                       │
│    │                                                         │
│    ├─→ Navigate to pages                                    │
│    ├─→ Find elements                                        │
│    ├─→ Perform actions (click, fill, etc.)                  │
│    ├─→ Extract data (text, attributes)                      │
│    └─→ Take screenshots (on failure)                        │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                    WEB APPLICATION                           │
│                                                              │
│  Shufersal Online E-Commerce Website                        │
│    │                                                         │
│    ├─→ Home Page                                            │
│    ├─→ Search Results                                       │
│    ├─→ Shopping Cart                                        │
│    └─→ Checkout (Login Wall)                                │
└─────────────────────────────────────────────────────────────┘
```

### Detailed Architecture

```
┌─────────────────────────────────────────────────────────────────────┐
│                         TEST LAYER                                   │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │  test_search_add_to_cart_checkout_blocked.py              │     │
│  │  ┌──────────────────────────────────────────────────┐     │     │
│  │  │  def test_search_add_to_cart_checkout_blocked(): │     │     │
│  │  │    home_page.search_product("Milk")              │     │     │
│  │  │    results_page.verify_search_results(...)       │     │     │
│  │  │    results_page.add_product_to_cart("milk")      │     │     │
│  │  │    cart_page.verify_and_proceed_to_checkout(...) │     │     │
│  │  │    checkout_page.verify_login_wall_and_go_back() │     │     │
│  │  │    cart_page.cleanup()                           │     │     │
│  │  └──────────────────────────────────────────────────┘     │     │
│  └────────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│                      FIXTURES LAYER                                  │
│  ┌────────────────────────────────────────────────────────────┐     │
│  │  conftest.py                                              │     │
│  │  ┌──────────────────────────────────────────────────┐     │     │
│  │  │  @pytest.fixture                                 │     │     │
│  │  │  def browser() -> Browser                        │     │     │
│  │  │      playwright = sync_playwright().start()      │     │     │
│  │  │      return playwright.chromium.launch()         │     │     │
│  │  │                                                   │     │     │
│  │  │  @pytest.fixture                                 │     │     │
│  │  │  def driver(browser, config) -> UIDriver         │     │     │
│  │  │      page = browser.new_page()                   │     │     │
│  │  │      return UIDriver(page, config)               │     │     │
│  │  │                                                   │     │     │
│  │  │  @pytest.fixture                                 │     │     │
│  │  │  def home_page(driver, config) -> HomePage       │     │     │
│  │  │      page = HomePage(driver, config)             │     │     │
│  │  │      page.open()                                 │     │     │
│  │  │      return page                                 │     │     │
│  │  └──────────────────────────────────────────────────┘     │     │
│  └────────────────────────────────────────────────────────────┘     │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│                    PAGE OBJECT LAYER                                 │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐              │
│  │  HomePage    │  │ ResultsPage  │  │  CartPage    │              │
│  │              │  │              │  │              │              │
│  │ - driver     │  │ - driver     │  │ - driver     │              │
│  │ - config     │  │ - product_   │  │ - config     │              │
│  │              │  │   tiles      │  │ - checkout_  │              │
│  │ Methods:     │  │ - product_   │  │   btn        │              │
│  │ - open()     │  │   titles     │  │ - clear_cart │              │
│  │ - search_    │  │ - no_results │  │   _btn       │              │
│  │   product()  │  │              │  │              │              │
│  │              │  │ Methods:     │  │ Methods:     │              │
│  │              │  │ - verify_    │  │ - open()     │              │
│  │              │  │   results()  │  │ - proceed_to │              │
│  │              │  │ - add_to_    │  │   _checkout()│              │
│  │              │  │   cart()     │  │ - clear_cart │              │
│  └──────────────┘  └──────────────┘  └──────────────┘              │
└─────────────────────────────────────────────────────────────────────┘
                              │
                              ▼
┌─────────────────────────────────────────────────────────────────────┐
│                   ABSTRACTION LAYER                                  │
│  ┌───────────────────────────────────────────────────────────┐      │
│  │  UIDriver                                                 │      │
│  │  ┌────────────────────────────────────────────────────┐   │      │
│  │  │  __init__(page: Page, config: ConfigManager)       │   │      │
│  │  │      self.page = page                              │   │      │
│  │  │      page.set_default_timeout(10000ms)             │   │      │
│  │  │      page.set_default_navigation_timeout(30000ms)  │   │      │
│  │  │                                                     │   │      │
│  │  │  by_css(selector) -> UIElement                     │   │      │
│  │  │      return UIElement(page.locator(selector))      │   │      │
│  │  │                                                     │   │      │
│  │  │  by_text(text) -> UIElement                        │   │      │
│  │  │      return UIElement(page.get_by_text(text))      │   │      │
│  │  │                                                     │   │      │
│  │  │  by_role(role, name) -> UIElement                  │   │      │
│  │  │      return UIElement(page.get_by_role(...))       │   │      │
│  │  └────────────────────────────────────────────────────┘   │      │
│  └───────────────────────────────────────────────────────────┘      │
│                                                                      │
│  ┌───────────────────────────────────────────────────────────┐      │
│  │  UIElement                                                │      │
│  │  ┌────────────────────────────────────────────────────┐   │      │
│  │  │  locator: Locator (Playwright)                     │   │      │
│  │  │                                                     │   │      │
│  │  │  click() -> None                                   │   │      │
│  │  │      locator.click()  # Auto-waits                 │   │      │
│  │  │                                                     │   │      │
│  │  │  fill(value) -> None                               │   │      │
│  │  │      locator.fill(value)  # Auto-waits             │   │      │
│  │  │                                                     │   │      │
│  │  │  text() -> str                                     │   │      │
│  │  │      return locator.inner_text().strip()           │   │      │
│  │  │                                                     │   │      │
│  │  │  is_visible() -> bool                              │   │      │
│  │  │      return locator.is_visible()  # Auto-waits     │   │      │
│  │  │                                                     │   │      │
│  │  │  click_if_visible(timeout=3000) -> bool            │   │      │
│  │  │      try: wait_for + click; return True            │   │      │
│  │  │      except TimeoutError: return False             │   │      │
│  │  └────────────────────────────────────────────────────┘   │      │
│  └───────────────────────────────────────────────────────────┘      │
└─────────────────────────────────────────────────────────────────────┘
```

---

## CI/CD Integration

### GitHub Actions Workflow

```
┌─────────────────────────────────────────────────────────────┐
│                     GIT REPOSITORY                           │
│                                                              │
│  Developer pushes code to GitHub                            │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                  TRIGGER CONDITIONS                          │
│                                                              │
│  ✓ Push to main/develop branch                              │
│  ✓ Pull request                                             │
│  ✓ Scheduled (daily at midnight)                            │
└─────────────────────────────────────────────────────────────┘
                          │
                          ▼
┌─────────────────────────────────────────────────────────────┐
│                GITHUB ACTIONS RUNNER                         │
│                                                              │
│  Step 1: Environment Setup                                  │
│  ┌──────────────────────────────────────────────────┐       │
│  │ - Checkout repository                            │       │
│  │ - Setup Python 3.12                              │       │
│  │ - Cache pip dependencies                         │       │
│  │ - Install requirements.txt                       │       │
│  │ - Install Playwright + Chromium                  │       │
│  └──────────────────────────────────────────────────┘       │
│                                                              │
│  Step 2: Test Execution                                     │
│  ┌──────────────────────────────────────────────────┐       │
│  │ pytest tests/ -v --html=report.html              │       │
│  │                                                   │       │
│  │ Running 4 tests...                               │       │
│  │ ✓ test_search_add_to_cart_checkout_blocked       │       │
│  │ ✓ test_checkout_empty_cart                       │       │
│  │ ✓ test_search_nonexistent_product                │       │
│  │ ✓ test_search_special_characters                 │       │
│  └──────────────────────────────────────────────────┘       │
│                                                              │
│  Step 3: Artifact Collection                                │
│  ┌──────────────────────────────────────────────────┐       │
│  │ - HTML test report                               │       │
│  │ - Screenshots (if tests failed)                  │       │
│  │ - Video recordings (optional)                    │       │
│  └──────────────────────────────────────────────────┘       │
└─────────────────────────────────────────────────────────────┘
                          │
              ┌───────────┴───────────┐
              │                       │
              ▼                       ▼
  ┌─────────────────────┐   ┌─────────────────────┐
  │  Upload to GitHub   │   │  Send Notifications │
  │  Artifacts          │   │  (Slack/Email)      │
  └─────────────────────┘   └─────────────────────┘
```

### CI/CD Pipeline Configuration

**`.github/workflows/test.yml`:**

```yaml
name: Test Automation

on:
  push:
    branches: [ main, develop ]
  pull_request:
    branches: [ main ]
  schedule:
    - cron: '0 0 * * *'  # Daily at midnight UTC

jobs:
  test:
    runs-on: ubuntu-latest
    
    steps:
    - name: Checkout code
      uses: actions/checkout@v3
    
    - name: Set up Python 3.12
      uses: actions/setup-python@v4
      with:
        python-version: '3.12'
    
    - name: Cache dependencies
      uses: actions/cache@v3
      with:
        path: ~/.cache/pip
        key: ${{ runner.os }}-pip-${{ hashFiles('requirements.txt') }}
        restore-keys: |
          ${{ runner.os }}-pip-
    
    - name: Install dependencies
      run: |
        python -m pip install --upgrade pip
        pip install -r requirements.txt
    
    - name: Install Playwright browsers
      run: playwright install chromium --with-deps
    
    - name: Run tests
      run: |
        pytest tests/ -v --html=report.html --self-contained-html
      continue-on-error: true
    
    - name: Upload test report
      uses: actions/upload-artifact@v3
      if: always()
      with:
        name: test-report
        path: report.html
        retention-days: 30
    
    - name: Upload screenshots on failure
      uses: actions/upload-artifact@v3
      if: failure()
      with:
        name: failure-screenshots
        path: test-results/
        retention-days: 7
    
    - name: Notify on failure (Slack)
      if: failure()
      uses: 8398a7/action-slack@v3
      with:
        status: ${{ job.status }}
        text: 'Test automation failed! Check artifacts for details.'
        webhook_url: ${{ secrets.SLACK_WEBHOOK }}
```

### Execution Flow in CI

```
START
  │
  ├─→ Trigger Event (push/PR/schedule)
  │
  ├─→ Spin up Ubuntu runner (fresh VM)
  │
  ├─→ Checkout repository code
  │
  ├─→ Setup Python 3.12 environment
  │
  ├─→ Install dependencies from requirements.txt
  │
  ├─→ Install Playwright + Chromium browser
  │
  ├─→ Run pytest (headless mode)
  │     │
  │     ├─→ Initialize fixtures
  │     │     ├─→ Browser instance (Chromium headless)
  │     │     ├─→ ConfigManager (load config.json)
  │     │     ├─→ UIDriver (with timeout settings)
  │     │     └─→ Page objects (HomePage, ResultsPage, etc.)
  │     │
  │     ├─→ Execute test cases
  │     │     ├─→ Test 1: Search + Add to Cart + Checkout
  │     │     ├─→ Test 2: Empty Cart Checkout
  │     │     ├─→ Test 3: Nonexistent Product
  │     │     └─→ Test 4: Special Characters
  │     │
  │     └─→ Generate HTML report with results
  │
  ├─→ Upload artifacts to GitHub
  │     ├─→ HTML test report (always)
  │     └─→ Screenshots (only on failure)
  │
  ├─→ Send notifications (if configured)
  │     ├─→ Slack message (on failure)
  │     └─→ Email alert (optional)
  │
  └─→ END (SUCCESS ✓ / FAILURE ✗)
```

---

## Design Patterns

### 1. Page Object Model (POM)

**Purpose:** Separate page structure from test logic

**Implementation:**
```python
class CartPage:
    def __init__(self, driver, config):
        self.driver = driver
        self.config = config
        
        # Elements defined once in constructor
        self.checkout_btn = driver.by_css("a[data-miglog-role='cart-summary-link']")
        self.cart_counter = driver.by_css("#cartTotalItems")
        self.clear_cart_btn = driver.by_role("button", name="ניקוי הסל")
    
    # Business logic methods
    def proceed_to_checkout(self):
        """Navigate to checkout page"""
        self.checkout_btn.click()
    
    def get_items_count(self) -> int:
        """Get number of items in cart"""
        text = self.cart_counter.text()
        return int(re.findall(r'\d+', text)[0])
    
    def clear_cart(self):
        """Remove all items from cart"""
        self.clear_cart_btn.click()
        self.confirm_clear_btn.click()
```

**Benefits:**
- ✅ **Reusability:** Page components used across multiple tests
- ✅ **Maintainability:** UI changes only affect page objects, not tests
- ✅ **Readability:** Tests read like business requirements
- ✅ **Encapsulation:** Element locators hidden from tests

---

### 2. Factory Pattern (UIDriver)

**Purpose:** Create UIElement instances with consistent configuration

**Implementation:**
```python
class UIDriver:
    def __init__(self, page: Page, config: ConfigManager):
        self.page = page
        self.config = config
        
        # Set timeouts once for all elements
        self.page.set_default_timeout(config.ui_timeout_ms)
        self.page.set_default_navigation_timeout(config.navigation_timeout_ms)
    
    # Factory methods - create UIElements consistently
    def by_css(self, selector: str) -> UIElement:
        return UIElement(self.page.locator(selector))
    
    def by_text(self, text: str) -> UIElement:
        return UIElement(self.page.get_by_text(text, exact=True))
    
    def by_role(self, role: str, name: str = None) -> UIElement:
        return UIElement(self.page.get_by_role(role, name=name))
```

**Benefits:**
- ✅ **Centralized creation:** All elements created through UIDriver
- ✅ **Consistent configuration:** Timeouts applied automatically
- ✅ **Easy extension:** Add new locator strategies in one place
- ✅ **Type safety:** Returns typed UIElement instances

---

### 3. Wrapper Pattern (UIElement)

**Purpose:** Wrap Playwright Locator with custom behavior

**Implementation:**
```python
@dataclass(frozen=True)
class UIElement:
    locator: Locator
    
    def click(self) -> None:
        """Click element (delegates to Playwright)"""
        self.locator.click()
    
    def text(self) -> str:
        """Get element text"""
        return self.locator.inner_text().strip()
    
    def is_visible(self) -> bool:
        """Check if element is visible"""
        return self.locator.is_visible()
    
    def click_if_visible(self, timeout: int = 3000) -> bool:
        """Custom method: Click only if element appears within timeout"""
        try:
            self.locator.first.wait_for(state="visible", timeout=timeout)
            self.locator.first.click()
            return True
        except TimeoutError:
            return False
```

**Benefits:**
- ✅ **Thin abstraction:** Mostly delegates to Playwright
- ✅ **Custom behavior:** Add convenience methods like `click_if_visible()`
- ✅ **Immutability:** Frozen dataclass ensures thread safety
- ✅ **Flexibility:** Can add logging, retries, or other cross-cutting concerns

---

### 4. Fixture Pattern (pytest)

**Purpose:** Setup and teardown test dependencies with dependency injection

**Implementation:**
```python
@pytest.fixture(scope="function")
def browser(playwright):
    """Provide browser instance for each test"""
    browser = playwright.chromium.launch(headless=True)
    yield browser
    browser.close()

@pytest.fixture(scope="function")
def driver(browser, config):
    """Provide UIDriver with fresh page for each test"""
    page = browser.new_page(viewport={'width': 1920, 'height': 1080})
    driver = UIDriver(page, config)
    driver.open(config.base_url)
    
    yield driver  # Test runs here
    
    page.close()  # Cleanup after test

@pytest.fixture
def home_page(driver, config):
    """Provide initialized HomePage"""
    page = HomePage(driver, config)
    page.open()
    return page
```

**Benefits:**
- ✅ **Automatic setup/teardown:** No manual cleanup needed
- ✅ **Dependency injection:** Tests receive ready-to-use objects
- ✅ **Test isolation:** Each test gets fresh browser context
- ✅ **Scope control:** Function-scoped prevents state leakage

---

## Data Flow

### Test Execution Flow

```
1. pytest Startup
   │
   ├─→ Discover test files (tests/test_*.py)
   │
   ├─→ Load conftest.py
   │
   ├─→ Initialize fixtures (based on scope)
   │     ├─→ config: Load config.json
   │     ├─→ playwright: Start Playwright
   │     ├─→ browser: Launch Chromium
   │     ├─→ driver: Create UIDriver (page + config)
   │     └─→ page objects: Create HomePage, ResultsPage, etc.
   │
   └─→ Execute each test function
         │
         ├─→ Test calls page object methods
         │     │
         │     ├─→ Page object uses driver to find elements
         │     │     │
         │     │     └─→ driver.by_css() returns UIElement
         │     │
         │     └─→ UIElement wraps Playwright Locator
         │           │
         │           └─→ Locator interacts with browser
         │                 │
         │                 └─→ Browser interacts with website
         │                       │
         │                       └─→ Website responds with HTML/data
         │
         ├─→ Test performs assertions
         │     │
         │     └─→ Pass ✓ or Fail ✗
         │
         └─→ Fixtures clean up
               ├─→ page.close()
               ├─→ browser.close()
               └─→ playwright.stop()
```

### Element Interaction Flow (Detailed)

```
Test Method: results_page.add_product_to_cart("milk")
    │
    ├─→ select_product_with_keyword("milk")
    │       │
    │       ├─→ get_product_cards()
    │       │       │
    │       │       ├─→ self.product_tiles.locator.all()
    │       │       │       │
    │       │       │       └─→ Playwright: Find all <li> elements
    │       │       │               │
    │       │       │               └─→ Browser: Return list of elements
    │       │       │
    │       │       └─→ Create ProductCard for each tile
    │       │
    │       └─→ Filter products by keyword in title
    │               │
    │               └─→ Return first matching product
    │
    ├─→ product.add_to_cart()
    │       │
    │       └─→ self.add_to_cart_btn.click()
    │               │
    │               ├─→ UIElement.click()
    │               │       │
    │               │       └─→ Locator.click()
    │               │               │
    │               │               ├─→ Wait for element (auto-wait)
    │               │               ├─→ Scroll element into view
    │               │               ├─→ Check element is visible
    │               │               ├─→ Check element is enabled
    │               │               └─→ Click element
    │               │                       │
    │               │                       └─→ Browser performs click
    │               │                               │
    │               │                               └─→ Website updates cart
    │               │
    │               └─→ Product added to cart ✓
    │
    └─→ close_delivery_popup_if_present()
            │
            └─→ self.popup_close_btn.click_if_visible(timeout=3000)
                    │
                    ├─→ Try to wait for popup (3 seconds)
                    │       │
                    │       ├─→ If visible: Click and return True
                    │       └─→ If timeout: Return False
                    │
                    └─→ Test continues regardless
```

---

## Configuration Management

### Config Flow

```
config.json (File)
    │
    ├─ base_url: "https://www.shufersal.co.il/online/"
    ├─ ui_timeout_ms: 10000
    └─ navigation_timeout_ms: 30000
        │
        ▼
ConfigManager.__init__()
    │
    ├─→ Load JSON file
    ├─→ Validate required fields
    │     └─→ Raise RuntimeError if missing base_url
    │
    └─→ Provide properties with defaults
        │
        ├─→ base_url (required, no default)
        ├─→ ui_timeout_ms (default: 10000)
        └─→ navigation_timeout_ms (default: 30000)
            │
            ▼
UIDriver.__init__(page, config)
    │
    ├─→ page.set_default_timeout(config.ui_timeout_ms)
    │     └─→ Applied to: click(), fill(), is_visible(), etc.
    │
    └─→ page.set_default_navigation_timeout(config.navigation_timeout_ms)
          └─→ Applied to: goto(), go_back(), reload()
              │
              ▼
All Playwright Operations Use These Timeouts
    │
    ├─→ Element operations: 10 seconds
    └─→ Page navigation: 30 seconds
```

### Configuration Hierarchy

```
┌─────────────────────────────────────────────────────┐
│ 1. config.json (Source of Truth)                    │
│ ─────────────────────────────────────────────────── │
│ Values set by developer/tester                      │
│ Committed to repository                             │
└─────────────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────────┐
│ 2. ConfigManager (Loader & Validator)               │
│ ─────────────────────────────────────────────────── │
│ Loads JSON on startup                               │
│ Validates required fields                           │
│ Provides defaults for optional fields               │
└─────────────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────────┐
│ 3. UIDriver (Applies to Page)                       │
│ ─────────────────────────────────────────────────── │
│ Sets default timeout for all elements               │
│ Sets navigation timeout for page operations         │
└─────────────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────────┐
│ 4. Playwright (Enforces Timeouts)                   │
│ ─────────────────────────────────────────────────── │
│ Uses configured timeouts for all operations         │
│ Throws TimeoutError if exceeded                     │
└─────────────────────────────────────────────────────┘
```

---

## Error Handling Strategy

### Timeout Hierarchy

```
┌─────────────────────────────────────────────────────────┐
│ Level 1: Global Configuration (config.json)             │
│ ─────────────────────────────────────────────────────── │
│ ui_timeout_ms: 10000          (element operations)      │
│ navigation_timeout_ms: 30000  (page navigation)         │
└─────────────────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────────────┐
│ Level 2: UIDriver (applies globally)                    │
│ ─────────────────────────────────────────────────────── │
│ page.set_default_timeout(10000)                         │
│ page.set_default_navigation_timeout(30000)              │
│                                                          │
│ Applied to ALL element and navigation operations        │
└─────────────────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────────────┐
│ Level 3: UIElement (custom for special cases)           │
│ ─────────────────────────────────────────────────────── │
│ click_if_visible(timeout=3000)                          │
│                                                          │
│ Shorter timeout for optional popups                     │
│ Catches TimeoutError and returns False                  │
└─────────────────────────────────────────────────────────┘
                    │
                    ▼
┌─────────────────────────────────────────────────────────┐
│ Level 4: Playwright Auto-Wait (built-in)                │
│ ─────────────────────────────────────────────────────── │
│ Automatically waits for:                                │
│ - Element to exist in DOM                               │
│ - Element to be visible                                 │
│ - Element to be stable (not animating)                  │
│ - Element to be enabled                                 │
│ - Element to be editable (for fill)                     │
└─────────────────────────────────────────────────────────┘
```

### Error Handling Types

#### 1. Configuration Errors (Fail-Fast)

```python
# ConfigManager validates on startup
try:
    return self._data["base_url"]
except KeyError as err:
    raise RuntimeError("Missing 'base_url' in config.json") from err

# Result: Clear error message, immediate failure
# No tests run if config is invalid
```

#### 2. Element Not Found (Let it Fail)

```python
# Don't catch - let Playwright report the error
def click(self) -> None:
    self.locator.click()  # TimeoutError if not found

# Result: Clear error message showing which element failed
# Stack trace points to exact line in page object
```

#### 3. Optional Elements (Graceful Handling)

```python
# Handle expected absences
def click_if_visible(self, timeout: int = 3000) -> bool:
    try:
        self.locator.first.wait_for(state="visible", timeout=timeout)
        self.locator.first.click()
        return True
    except TimeoutError:
        return False  # Element not present, that's OK

# Result: Test continues, popup absence is expected behavior
```

#### 4. Network/Availability Errors (Retry in CI)

```yaml
# GitHub Actions - continue on error, upload artifacts
- name: Run tests
  run: pytest tests/ -v
  continue-on-error: true

- name: Upload artifacts
  if: always()
  ...
```

---

## Key Architectural Decisions

### 1. Page Object Model
**Decision:** Use POM for all page interactions

**Rationale:**
- Separates page structure from test logic
- Makes tests readable and maintainable
- Easy to update when UI changes

**Trade-offs:**
- More initial setup (creating page classes)
- Worth it for maintainability in larger suites

---

### 2. Thin Abstraction Layer
**Decision:** UIDriver and UIElement are thin wrappers over Playwright

**Rationale:**
- Don't hide Playwright's power
- Easy to access underlying Playwright features
- Minimal learning curve for Playwright users

**Trade-offs:**
- Could add more convenience methods
- Chose simplicity over feature richness

---

### 3. Rely on Playwright Auto-Wait
**Decision:** No explicit waits in page objects

**Rationale:**
- Playwright's auto-wait is intelligent and reliable
- Reduces test flakiness
- Cleaner code without sleep() or explicit waits

**Trade-offs:**
- Need to understand Playwright's auto-wait behavior
- Some edge cases (popups) require custom handling

---

### 4. Immutable UIElement
**Decision:** UIElement is a frozen dataclass

**Rationale:**
- Thread-safe by default
- Prevents accidental mutation
- Clear intent (elements don't change)

**Trade-offs:**
- Can't modify element after creation
- Not an issue in practice

---

### 5. Function-Scoped Fixtures
**Decision:** Browser and driver are function-scoped

**Rationale:**
- Complete isolation between tests
- No state leakage
- Each test gets fresh browser

**Trade-offs:**
- Slower than session-scoped (new browser per test)
- Worth it for reliability and isolation

---

### 6. Configuration-Driven Timeouts
**Decision:** Externalize timeouts to config.json

**Rationale:**
- Easy to adjust without code changes
- Different environments can have different timeouts
- CI can use longer timeouts if needed

**Trade-offs:**
- One more file to maintain
- Worth it for flexibility

---

### 7. Hebrew Text Selectors
**Decision:** Use Hebrew text for some selectors (e.g., "ניקוי הסל")

**Rationale:**
- More reliable than CSS classes (less likely to change)
- Reflects actual user experience
- by_text() and by_role() are semantic selectors

**Trade-offs:**
- Harder for non-Hebrew speakers to read
- Comments explain what each selector targets

---

## Summary

### Architecture Philosophy

This framework follows these principles:

1. **Simplicity over Complexity**
   - Thin abstractions
   - Minimal custom code
   - Leverage Playwright's built-in features

2. **Reliability over Speed**
   - Fresh browser per test
   - No shared state
   - Complete isolation

3. **Maintainability over Brevity**
   - Page Object Model
   - Clear separation of concerns
   - Well-documented code

4. **Flexibility over Rigidity**
   - Configuration-driven
   - Easy to extend
   - Works in CI and local environments

### Technology Stack

- **Language:** Python 3.12+
- **Automation:** Playwright 1.49.1+
- **Test Framework:** pytest 9.0.2+
- **Browser:** Chromium (latest)
- **CI/CD:** GitHub Actions (recommended)
- **Reporting:** pytest-html

### Success Metrics

✅ **All tests passing** in CI and local environments
✅ **No flaky tests** - consistent pass/fail behavior
✅ **Fast feedback** - tests complete in < 2 minutes
✅ **Clear failures** - error messages point to exact issue
✅ **Easy maintenance** - page changes don't break all tests
✅ **CI-ready** - runs headless without modification

---

*This design document reflects the current architecture of the test automation framework. It should be updated as the framework evolves.*

**Last Updated:** December 2024
**Version:** 1.0.0
