def test_search_special_characters_handles_gracefully(home_page, results_page):
    home_page.search_product("!@#$%^&*()")

    # Assert page is still functional (one meaningful condition)
    assert (
            results_page.has_no_results()
            or results_page.product_titles.locator.count() > 0
    ), "Search page should render without crashing"

