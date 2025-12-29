class ProductCard:
    def __init__(self, driver, tile_element):
        self.driver = driver
        self.tile = tile_element

        # Product title - simplified
        self.title_element = self.tile.locator("strong")

        # Add to cart button - using class
        self.add_to_cart_btn = self.tile.locator("button.js-add-to-cart")

    def get_title(self) -> str:
        return self.title_element.inner_text().strip()

    def add_to_cart(self) -> None:
        self.add_to_cart_btn.click()