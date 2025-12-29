from dataclasses import dataclass
from playwright.sync_api import Locator, TimeoutError


@dataclass(frozen=True)
class UIElement:
    locator: Locator

    def click(self) -> None:
        self.locator.click()

    def fill(self, value: str) -> None:
        self.locator.fill(value)

    def text(self) -> str:
        return self.locator.inner_text().strip()

    def all_texts(self) -> list[str]:
        return [t.strip() for t in self.locator.all_inner_texts()]

    def find_by_text(self, text: str, *, exact: bool = True) -> 'UIElement':
        return UIElement(self.locator.get_by_text(text, exact=exact))

    def is_visible(self) -> bool:
        return self.locator.is_visible()

    def click_if_visible(self, timeout: int = 3000) -> bool:
        """Try to click element if visible within timeout. Returns True if clicked."""
        try:
            self.locator.first.wait_for(state="visible", timeout=timeout)
            self.locator.first.click()
            return True
        except TimeoutError:
            return False