class CheckoutPage:
    def __init__(self, driver):
        self.driver = driver

        # Login form - using ID
        self.login_modal = driver.by_css("#loginForm")

    def is_login_required(self) -> bool:
        if "login" in self.driver.page.url.lower():
            return True

        return self.login_modal.is_visible()

    def go_back(self) -> None:
        self.driver.page.go_back()

    def verify_blocked_by_login(self) -> dict:
        is_blocked = self.is_login_required()

        return {
            'blocked': is_blocked,
            'message': 'Blocked by login wall' if is_blocked else 'Not blocked'
        }

    def verify_login_wall_and_go_back(self):
        login_result = self.verify_blocked_by_login()
        assert login_result['blocked'], "Should be blocked by login"

        self.go_back()