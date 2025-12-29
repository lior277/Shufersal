from playwright.sync_api import Page

from config.config_manager import ConfigManager
from core.ui_element import UIElement


class UIDriver:
    def __init__(self, page: Page, config: ConfigManager):
        self.page = page
        self.config = config

        # Set default timeout for element operations (clicks, waits)
        self.page.set_default_timeout(config.ui_timeout_ms)

        # Set navigation timeout for page.goto
        self.page.set_default_navigation_timeout(config.navigation_timeout_ms)

    def open(self, url: str) -> None:
        self.page.goto(url)

    def by_css(self, selector: str) -> UIElement:
        return UIElement(self.page.locator(selector))

    def by_text(self, text: str, exact: bool = True) -> UIElement:
        return UIElement(self.page.get_by_text(text, exact=exact))

    def by_role(self, role: str, name: str = None, exact: bool = False) -> UIElement:
        return UIElement(self.page.get_by_role(role, name=name, exact=exact))

    def by_label(self, text: str, exact: bool = True) -> UIElement:
        return UIElement(self.page.get_by_label(text, exact=exact))

    def by_placeholder(self, text: str, exact: bool = True) -> UIElement:
        return UIElement(self.page.get_by_placeholder(text, exact=exact))