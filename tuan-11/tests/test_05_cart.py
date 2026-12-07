"""Bộ kiểm thử Chức năng 4 – Màn giỏ hàng YOUR CART (CartPage – Tuần 9 tái cấu trúc POM)."""

from conftest import OUTPUT_DIR
from pages import CartPage, ProductsPage


def test_empty_cart_initial_state(logged_in_driver) -> None:
    """Ca biên: Mở YOUR CART khi chưa thêm sản phẩm phải hiển thị giỏ trống."""
    products_page = ProductsPage(logged_in_driver)
    cart_page = CartPage(logged_in_driver)

    products_page.open_cart()
    assert cart_page.is_loaded()
    assert cart_page.get_item_count() == 0
    assert cart_page.get_cart_badge() is None

    cart_page.continue_shopping()
    assert products_page.is_loaded()


def test_add_two_items_and_verify_in_cart(logged_in_driver) -> None:
    """Thêm 2 sản phẩm từ PRODUCTS và kiểm tra danh sách tên, đơn giá trong YOUR CART."""
    products_page = ProductsPage(logged_in_driver)
    cart_page = CartPage(logged_in_driver)

    products_page.add_first_available_to_cart()
    products_page.wait().until(lambda d: products_page.get_cart_badge() == "1")
    products_page.add_first_available_to_cart()
    products_page.wait().until(lambda d: products_page.get_cart_badge() == "2")

    products_page.open_cart()
    assert cart_page.is_loaded()
    assert "Sauce Labs Backpack" in cart_page.get_visible_titles()
    assert "$29.99" in cart_page.get_visible_prices()
    cart_page.save_screenshot(OUTPUT_DIR, "pom_05_cart_two_items.png")


def test_remove_items_checkout_navigation_and_empty_cart(logged_in_driver) -> None:
    """Xóa từng món, kiểm tra điều hướng CHECKOUT và đưa giỏ hàng về trạng thái trống."""
    products_page = ProductsPage(logged_in_driver)
    cart_page = CartPage(logged_in_driver)

    # Xóa món đầu tiên -> còn 1 món (Sauce Labs Bike Light)
    cart_page.remove_first_item()
    cart_page.wait().until(lambda d: cart_page.get_cart_badge() == "1")
    assert cart_page.get_visible_titles() == ["Sauce Labs Bike Light"]

    # Kiểm tra nút CHECKOUT mở được màn CHECKOUT: INFORMATION rồi hủy quay về PRODUCTS
    assert cart_page.proceed_to_checkout_and_cancel() is True
    assert products_page.is_loaded()
    assert products_page.get_cart_badge() == "1"

    # Mở lại giỏ và xóa món cuối cùng về trạng thái trống
    products_page.open_cart()
    assert cart_page.is_loaded()
    cart_page.remove_first_item()
    cart_page.wait().until(lambda d: cart_page.get_item_count() == 0)
    assert cart_page.get_cart_badge() is None
    cart_page.save_screenshot(OUTPUT_DIR, "pom_05_cart_cleared.png")
