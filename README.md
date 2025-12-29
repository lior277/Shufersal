# Shufersal Online - Test Automation Framework

Comprehensive test automation framework for Shufersal Online e-commerce website using Python, Playwright, and pytest.

## 🚀 Setup Instructions

### Prerequisites
- Python 3.12+
- Git

### Installation Steps

1. **Clone the repository:**
```bash
git clone <repository-url>
cd Shufersal
```

2. **Create virtual environment:**
```bash
python -m venv .venv
```

3. **Activate virtual environment:**
```bash
# Windows
.venv\Scripts\activate

# Linux/Mac
source .venv/bin/activate
```

4. **Install dependencies:**
```bash
pip install -r requirements.txt
```

5. **Install Playwright browsers:**
```bash
playwright install chromium
```

## 🧪 Running Tests

### Run all tests (headless):
```bash
pytest tests/ -v
```

### Run with browser visible (headed mode):
```bash
pytest tests/ -v --headed
```

### Run specific test:
```bash
pytest tests/test_search_add_to_cart_checkout_blocked.py -v --headed
```

### Run with slower execution (for debugging):
```bash
pytest tests/ -v --headed --slowmo 1000
```

### Generate HTML report:
```bash
pytest tests/ --html=report.html --self-contained-html
```

## 🏗️ Project Structure

```
Shufersal/
├── config/
│   ├── config.json              # Configuration (base URL, timeouts)
│   └── config_manager.py        # Config loader
├── core/
│   ├── ui_driver.py            # Page wrapper with locator methods
│   └── ui_element.py           # Element wrapper for Playwright Locator
├── pages/
│   ├── home_page.py            # Home page object
│   ├── results_page.py         # Search results page object
│   ├── cart_page.py            # Shopping cart page object
│   ├── checkout_page.py        # Checkout page object
│   └── product_card.py         # Product tile component
├── tests/
│   ├── conftest.py             # Pytest fixtures
│   ├── test_search_add_to_cart_checkout_blocked.py
│   ├── test_checkout_empty_cart.py
│   ├── test_search_nonexistent_product_shows_no_results.py
│   └── test_search_special_characters.py
├── requirements.txt            # Python dependencies
├── README.md                   # This file
└── design.md                   # Architecture & design document
```

## 🌐 Browser Used

**Chromium** (via Playwright)
- **Version:** Latest stable (auto-updated by Playwright)
- **Why Chromium:** 
  - Cross-platform consistency
  - Fast execution
  - Built-in support in Playwright
  - Chrome DevTools Protocol support
  - Reliable automation capabilities

## ⚙️ Configuration

Edit `config/config.json` to customize:

```json
{
  "base_url": "https://www.shufersal.co.il/online/",
  "ui_timeout_ms": 10000,
  "navigation_timeout_ms": 30000
}
```

**Configuration Parameters:**
- **base_url**: Base URL of the Shufersal Online website
- **ui_timeout_ms**: Timeout for element operations (clicks, visibility checks) - Default: 10 seconds
- **navigation_timeout_ms**: Timeout for page navigation (goto, go_back) - Default: 30 seconds

## 🧩 Test Coverage

### 1. Positive Flow: Search → Add to Cart → Checkout Blocked
**File:** `test_search_add_to_cart_checkout_blocked.py`

**Steps:**
1. Search for product ("Milk")
2. Verify search results contain keyword (at least 2 out of 3 results)
3. Select and add product to cart
4. Navigate to cart and verify product is present
5. Proceed to checkout
6. Verify login wall blocks checkout (guest user)
7. Go back to cart
8. Clean up cart (remove all items)

**Expected Result:** Login wall prevents guest checkout ✅

---

### 2. Empty Cart Flow
**File:** `test_checkout_empty_cart.py`

**Steps:**
1. Navigate directly to checkout with empty cart
2. Verify system blocks checkout or redirects to login

**Expected Result:** System prevents checkout with empty cart ✅

---

### 3. Negative Test: Non-Existent Product
**File:** `test_search_nonexistent_product_shows_no_results.py`

**Steps:**
1. Search for non-existent product ("XYZ999NONEXISTENT")
2. Verify "no results" message appears

**Expected Result:** System shows "no results found" message ✅

---

### 4. Negative Test: Special Characters
**File:** `test_search_special_characters.py`

**Steps:**
1. Search using only special characters ("!@#$%^&*()")
2. Verify system handles gracefully (no crash)

**Expected Result:** System doesn't crash, handles input gracefully ✅

## ⚠️ Known Limitations & Assumptions

### Authentication:
- ✅ Tests run as **guest user** (not logged in)
- ✅ Checkout is blocked by login wall (expected behavior)
- ❌ No actual orders are placed
- ❌ No user registration/login flow automated

### Delivery Address:
- ❌ **Mocked/Skipped**: Delivery address selection is not automated
- ⚠️ Some cart operations may redirect to login due to missing delivery address
- ✅ Tests handle this gracefully by checking URL for "login" redirect

### Product Availability:
- ⚠️ Tests may fail if searched products are out of stock
- ⚠️ Product names/prices may change over time
- ✅ Generic search terms ("Milk") used to minimize brittleness
- ✅ Tests select first available product if keyword match not found

### Popups & Modals:
- ✅ Delivery popup auto-close is handled with 3-second timeout
- ⚠️ Other popups (cookie consent, promotions) may appear occasionally
- ✅ Popup handling is graceful (won't fail test if popup doesn't appear)

### Hebrew Language:
- ✅ Website is in Hebrew (RTL - Right-to-Left)
- ✅ Some selectors use Hebrew text for reliability (e.g., "ניקוי הסל" for clear cart)
- ✅ Comments and code are in English for maintainability

### Network Dependencies:
- ⚠️ Tests require stable internet connection
- ⚠️ Website availability affects test execution
- ❌ No API mocking - tests interact with real website
- ⚠️ Website downtime will cause test failures

### Cart Cleanup:
- ✅ Tests clean up cart after execution
- ⚠️ Multiple `.deleteCartContainer` elements exist (mobile + desktop versions)
- ✅ Using `.first` to handle strict mode violations in Playwright

### Browser State:
- ✅ Each test starts with fresh browser context
- ✅ No cookies/session persistence between tests
- ✅ Cart state is isolated per test
- ✅ No data pollution between test runs

### Strict Mode Violations:
- ⚠️ Website has duplicate elements (mobile + desktop) for same functionality
- ✅ Using `.first` or `.locator.first` to handle multiple matches
- ✅ More specific selectors used where possible

### Timeouts:
- ✅ Global timeouts configured in `config.json`
- ✅ Element operations: 10 seconds (configurable)
- ✅ Page navigation: 30 seconds (configurable)
- ✅ Special cases (popups): 3 seconds (hardcoded)

## 🏛️ Architecture Highlights

### Page Object Model (POM):
- **Separation of Concerns:** Page structure separate from test logic
- **Reusability:** Page components can be reused across multiple tests
- **Maintainability:** UI changes only affect page objects, not tests

### UIDriver Abstraction:
- **Wraps Playwright Page:** Provides semantic locator methods
- **Methods:** `by_css()`, `by_text()`, `by_role()`, `by_label()`, `by_placeholder()`
- **Centralized Configuration:** Timeouts set once, applied everywhere
- **Factory Pattern:** Creates UIElement instances consistently

### UIElement Wrapper:
- **Wraps Playwright Locator:** Thin abstraction over Playwright API
- **Consistent Interface:** Standard methods for all element operations
- **Auto-Waiting:** Leverages Playwright's built-in auto-wait
- **Optional Elements:** `click_if_visible()` for popups that may not appear
- **Immutable:** `@dataclass(frozen=True)` for thread safety

### Fixture-Based Setup:
- **Automatic Setup/Teardown:** pytest fixtures manage test lifecycle
- **Dependency Injection:** Tests receive ready-to-use page objects
- **Test Isolation:** Each test gets fresh browser context
- **Scope Control:** Function-scope ensures no state leakage

### Design Patterns Used:
1. **Page Object Model** - Encapsulate page structure
2. **Factory Pattern** - UIDriver creates UIElements
3. **Wrapper Pattern** - UIElement wraps Playwright Locator
4. **Fixture Pattern** - pytest manages dependencies

## 🐛 Troubleshooting

### Tests timeout:
**Symptoms:** Tests fail with "Timeout exceeded" errors

**Solutions:**
1. Check internet connection
2. Increase timeouts in `config/config.json`:
   ```json
   {
     "ui_timeout_ms": 20000,
     "navigation_timeout_ms": 60000
   }
   ```
3. Run in headed mode to see what's happening:
   ```bash
   pytest tests/ -v --headed
   ```

---

### Element not found:
**Symptoms:** Tests fail with "Locator resolved to 0 elements" or "Locator not found"

**Solutions:**
1. Website HTML may have changed
2. Run in headed mode with slow-mo to debug:
   ```bash
   pytest tests/ -v --headed --slowmo 1000
   ```
3. Check if element selector needs updating in page objects
4. Inspect element in browser DevTools for correct selector

---

### Strict mode violations:
**Symptoms:** Tests fail with "strict mode violation: locator resolved to 2+ elements"

**Solutions:**
1. Multiple elements match the selector (e.g., mobile + desktop versions)
2. Add `.first` to selector in page object:
   ```python
   self.element.locator.first.click()
   ```
3. Or use more specific selector:
   ```python
   self.element = driver.by_css(".desktop-only .button")
   ```

---

### Tests fail intermittently:
**Symptoms:** Tests pass sometimes, fail other times

**Possible Causes:**
1. **Network latency** - Increase timeouts
2. **Popups appearing randomly** - Already handled with `click_if_visible()`
3. **Product out of stock** - Test will select alternative product
4. **Website maintenance** - Check website availability manually

**Solutions:**
1. Run tests multiple times to identify pattern
2. Check test logs for specific failure point
3. Verify website is accessible and functional

---

### Browser doesn't close:
**Symptoms:** Chromium processes remain after tests

**Solutions:**
1. Ensure fixtures are properly scoped
2. Check conftest.py has proper cleanup:
   ```python
   yield driver
   page.close()  # Cleanup
   ```
3. Kill orphaned processes manually:
   ```bash
   # Windows
   taskkill /F /IM chrome.exe
   
   # Linux/Mac
   pkill -f chromium
   ```

---

### Import errors:
**Symptoms:** `ModuleNotFoundError` or `ImportError`

**Solutions:**
1. Ensure virtual environment is activated
2. Reinstall dependencies:
   ```bash
   pip install -r requirements.txt
   ```
3. Verify Python version:
   ```bash
   python --version  # Should be 3.12+
   ```

## 📊 Test Reports

Generate HTML report with embedded results:
```bash
pytest tests/ --html=report.html --self-contained-html
```

The report includes:
- ✅ Test execution summary
- ✅ Pass/fail status for each test
- ✅ Execution time
- ✅ Error messages and stack traces
- ✅ Environment details (Python version, packages, etc.)

## 🔄 CI/CD Integration

This framework is designed to run in CI/CD pipelines. See `design.md` for:
- GitHub Actions workflow configuration
- CI/CD architecture diagrams
- Automated test execution setup
- Artifact upload (reports, screenshots)
- Notification integration (Slack, email)

**Quick CI Setup:**
1. Copy `.github/workflows/test.yml` from design.md
2. Configure secrets (SLACK_WEBHOOK, etc.)
3. Push to GitHub
4. Tests run automatically on every push/PR

## 📚 Additional Resources

- **Playwright Documentation:** https://playwright.dev/python/
- **pytest Documentation:** https://docs.pytest.org/
- **Page Object Model Pattern:** https://playwright.dev/python/docs/pom
- **Architecture Details:** See `design.md` in this repository

## 📝 Contributing

When adding new tests or pages:
1. Follow Page Object Model pattern
2. Use UIDriver methods for element location
3. Add fixtures to conftest.py if needed
4. Update this README with new test coverage
5. Ensure tests clean up after themselves

## 📄 License

This is an assignment project for educational purposes.

## 👤 Author

**QA Automation Engineer Assignment**
- Framework: Python + Playwright + pytest
- Pattern: Page Object Model
- CI/CD Ready: GitHub Actions compatible
- Documentation: Comprehensive README + Design document

---

**Last Updated:** December 2024
**Framework Version:** 1.0.0
**Python Version:** 3.12+
**Playwright Version:** 1.49.1+
