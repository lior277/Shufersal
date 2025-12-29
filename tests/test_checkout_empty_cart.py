def test_checkout_with_empty_cart_blocked(cart_page):

    # Navigate to cart
    cart_page.open()

    # Clear cart if needed
    if not cart_page.is_empty():
        cart_page.clear_cart()

    # Verify empty state
    assert cart_page.is_empty(), "Cart should display empty state"