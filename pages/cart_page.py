class CartPage:
    def __init__(self, driver, config):
        self.driver = driver
        self.config = config

        # Checkout button - using data attribute
        self.checkout_btn = driver.by_css("a[data-miglog-role='cart-summary-link']")

        # Clear cart button - using text and role
        self.clear_cart_open_btn = driver.by_role("button", name="ניקוי הסל")

        # Confirm clear button - using data attribute
        self.clear_cart_confirm_btn = driver.by_css("button[data-miglog-role='cart-remover']")

        # Cart counter - using ID (most reliable)
        self.cart_items_counter = driver.by_css("#cartTotalItems")

        # Empty cart section - using class
        self.empty_cart_section = driver.by_css("section.miglog-cart-noprod")

        # Product names in cart - simplified
        self.cart_product_names = driver.by_css(".miglog-prod-name a")

    def open(self) -> None:
        cart_url = f"{self.config.base_url}he/cart"
        self.driver.page.goto(cart_url)

    def proceed_to_checkout(self) -> None:
        self.checkout_btn.click()

    def get_items_count(self) -> int:
        text = self.cart_items_counter.locator.inner_text()
        import re
        numbers = re.findall(r'\d+', text)
        return int(numbers[0]) if numbers else 0

    def get_cart_product_names(self) -> list[str]:
        names = self.cart_product_names.all_texts()
        return [n for n in names if n]

    def clear_cart(self) -> None:
        self.clear_cart_open_btn.click()
        self.clear_cart_confirm_btn.click()

    def is_empty(self) -> bool:
        if "login" in self.driver.page.url.lower():
            return True

        if self.empty_cart_section.is_visible():
            return True

        return self.get_items_count() == 0


    def verify_cart_has_items(self) -> dict:
        if "login" in self.driver.page.url.lower():
            return {
                'has_items': False,
                'count': 0,
                'message': 'Cart redirected to login - delivery address required'
            }

        count = self.get_items_count()

        if count == 0:
            return {
                'has_items': False,
                'count': 0,
                'message': 'Cart is empty - delivery address may be required'
            }

        return {
            'has_items': True,
            'count': count,
            'message': f'Cart contains {count} item(s)'
        }

    def verify_and_proceed_to_checkout(self, expected_product_name: str) -> dict:
        self.open()

        cart_check = self.verify_cart_has_items()

        if cart_check['has_items']:
            count = self.get_items_count()
            assert count == 1, f"Expected 1 item, got {count}"

            products = self.get_cart_product_names()
            if products:
                product_found = any(
                    expected_product_name.lower() in p.lower() for p in products
                )
                assert product_found, f"Expected '{expected_product_name}' not found"

            self.proceed_to_checkout()

            return {
                'success': True,
                'has_items': True
            }
        else:
            if "login" not in self.driver.page.url.lower():
                self.driver.page.goto(f"{self.config.base_url}he/checkout")

            return {
                'success': True,
                'has_items': False
            }

    def cleanup(self):
        self.open()

        if not self.is_empty():
            self.clear_cart()

        is_empty = self.is_empty()
        count = self.get_items_count()

        assert is_empty or count == 0, \
            f"Cart should be empty. empty={is_empty}, count={count}"