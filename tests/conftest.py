from collections.abc import Generator

import pytest
from playwright.sync_api import Browser, ViewportSize, sync_playwright

from config.config_manager import ConfigManager
from core.ui_driver import UIDriver
from pages.home_page import HomePage
from pages.cart_page import CartPage
from pages.checkout_page import CheckoutPage
from pages.results_page import ResultsPage


@pytest.fixture(scope="session")
def config() -> ConfigManager:
    return ConfigManager()


@pytest.fixture(scope="session")
def browser() -> Generator[Browser, None, None]:
    with sync_playwright() as p:
        browser = p.chromium.launch(headless=False)
        yield browser
        browser.close()


@pytest.fixture
def driver(
    browser: Browser,
    config: ConfigManager,
) -> Generator[UIDriver, None, None]:
    context = browser.new_context(
        viewport=ViewportSize(width=1920, height=1080)
    )
    page = context.new_page()
    driver = UIDriver(page, config)
    driver.open(config.base_url)
    yield driver
    context.close()


@pytest.fixture
def home_page(driver: UIDriver, config: ConfigManager) -> HomePage:
    return HomePage(driver, config)


@pytest.fixture
def results_page(driver: UIDriver) -> ResultsPage:
    return ResultsPage(driver)


@pytest.fixture
def cart_page(driver: UIDriver, config: ConfigManager) -> CartPage:
    return CartPage(driver, config)


@pytest.fixture
def checkout_page(driver: UIDriver) -> CheckoutPage:
    return CheckoutPage(driver)
