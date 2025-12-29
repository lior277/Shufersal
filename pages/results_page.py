class ResultsPage:
    def __init__(self, driver):
        self.driver = driver

        self.product_tiles = driver.by_css("#mainProductGrid > li")
        self.product_titles = driver.by_css(".tile strong")
        self.product_descriptions = driver.by_css(".tile .description")
        self.no_results_section = driver.by_css(".noSearchResult")

        # Popup elements
        self.delivery_popup = driver.by_css(".wrapper-header .text-header")
        self.popup_close_btn = driver.by_css("button.btnClose[data-dismiss='modal']")

    def has_no_results(self) -> bool:
        return self.no_results_section.locator.first.is_visible()

    def get_first_product_titles(self, count: int) -> list[str]:
        all_titles = self.product_titles.all_texts()
        return [t.strip() for t in all_titles if t][:count]

    def get_first_product_descriptions(self, count: int) -> list[str]:
        all_descriptions = self.product_descriptions.all_texts()
        return [d.strip() for d in all_descriptions if d][:count]

    def get_product_cards(self) -> list:
        from pages.product_card import ProductCard
        tiles = self.product_tiles.locator.all()
        return [ProductCard(self.driver, tile) for tile in tiles]

    def verify_search_results_contain_keyword(self, keyword: str, count: int = 3, min_matches: int = 2) -> dict:
        titles = self.get_first_product_titles(count)
        descriptions = self.get_first_product_descriptions(count)

        if not titles:
            return {
                'success': False,
                'matches': 0,
                'titles': [],
                'message': 'No search results found'
            }

        matches = 0
        for i in range(min(len(titles), count)):
            title = titles[i] if i < len(titles) else ""
            desc = descriptions[i] if i < len(descriptions) else ""
            combined = (title + " " + desc).lower()
            if keyword.lower() in combined:
                matches += 1

        success = matches >= min_matches
        message = f"{matches} out of {len(titles)} results contain '{keyword}'"

        return {
            'success': success,
            'matches': matches,
            'titles': titles,
            'message': message
        }

    def select_product_with_keyword(self, keyword: str, max_check: int = 5):
        products = self.get_product_cards()

        if not products:
            return None, None

        for product in products[:max_check]:
            title = product.get_title()
            if title and keyword.lower() in title.lower():
                return product, title

        for product in products[:max_check]:
            title = product.get_title()
            if title:
                return product, title

        return products[0], products[0].get_title()

    def close_delivery_popup_if_present(self):
        """Try to close delivery popup if it appears."""
        popup_found = self.delivery_popup.click_if_visible(timeout=3000)
        if popup_found:
            self.popup_close_btn.click_if_visible(timeout=1000)

    def add_product_to_cart(self, keyword: str) -> dict:
        product, product_name = self.select_product_with_keyword(keyword)

        if not product:
            return {
                'success': False,
                'product_name': None
            }

        product.add_to_cart()

        self.close_delivery_popup_if_present()

        return {
            'success': True,
            'product_name': product_name
        }