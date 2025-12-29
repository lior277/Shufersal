class HomePage:
    def __init__(self, driver, config):
        self.driver = driver
        self.config = config

    def open(self) -> None:
        home_url = f"{self.config.base_url}he"
        self.driver.page.goto(home_url)

    def search_product(self, product: str) -> None:
        search_url = f"{self.config.base_url}he/search?q={product.upper()}"
        self.driver.page.goto(search_url)