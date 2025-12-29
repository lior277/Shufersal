def test_search_add_to_cart_checkout_blocked(
    home_page,
    results_page,
    cart_page,
    checkout_page,
):
    home_page.search_product("Milk")

    search_result = results_page.verify_search_results_contain_keyword(
        keyword="Milk",
        count=3,
        min_matches=2
    )
    assert search_result['success'], search_result['message']

    add_result = results_page.add_product_to_cart("milk")
    assert add_result['success'], "Failed to add product"

    cart_result = cart_page.verify_and_proceed_to_checkout(add_result['product_name'])
    assert cart_result['success']

    checkout_page.verify_login_wall_and_go_back()

    cart_page.cleanup()
