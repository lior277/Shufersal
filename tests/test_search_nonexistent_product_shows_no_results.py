def test_search_nonexistent_product_shows_no_results(home_page, results_page):
    home_page.search_product("XYZ999NONEXISTENT")

    # Playwright auto-waits, no need for wait_for_results()
    assert results_page.has_no_results(), "Should show no results message"