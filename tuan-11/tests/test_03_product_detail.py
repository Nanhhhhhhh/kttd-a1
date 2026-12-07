"""Bộ kiểm thử Chức năng 2 – Chi tiết sản phẩm & quay lại (ProductDetailPage – Tuần 7 tái cấu trúc POM)."""

import pytest
from selenium.common.exceptions import StaleElementReferenceException

from conftest import OUTPUT_DIR
from pages import ProductDetailPage, ProductsPage


def test_open_product_detail_matches_name_and_price(logged_in_driver) -> None:
    """Mở chi tiết sản phẩm đầu tiên, đối chiếu tên bằng UiAutomator và giá sau scrollGesture."""
    products_page = ProductsPage(logged_in_driver)
    detail_page = ProductDetailPage(logged_in_driver)

    expected_name, expected_price = products_page.open_first_product()
    assert detail_page.is_loaded()
    assert detail_page.get_title_by_uiautomator(expected_name) == expected_name
    assert detail_page.get_price_after_scroll() == expected_price
    detail_page.save_screenshot(OUTPUT_DIR, "pom_03_product_detail.png")

    detail_page.back_to_products()
    assert products_page.is_loaded()


def test_scroll_to_onesie_and_toggle_cart_from_detail(logged_in_driver) -> None:
    """Cuộn bằng UiScrollable tới Sauce Labs Onesie, thêm và xóa giỏ hàng từ màn Chi tiết."""
    products_page = ProductsPage(logged_in_driver)
    detail_page = ProductDetailPage(logged_in_driver)

    products_page.scroll_and_open_product("Sauce Labs Onesie")
    assert detail_page.is_loaded()
    assert detail_page.get_price_after_scroll() == "$7.99"

    detail_page.add_to_cart()
    assert products_page.get_cart_badge() == "1"
    detail_page.remove_from_cart()
    assert products_page.get_cart_badge() is None

    detail_page.back_to_products()
    assert products_page.is_loaded()
    products_page.scroll_screen(direction="up", percent=1.0)


def test_device_back_unmounts_detail_and_raises_stale_element(logged_in_driver) -> None:
    """Ca ngoại lệ: Gọi driver.back() hủy màn Chi tiết và gây StaleElementReferenceException trên phần tử cũ."""
    products_page = ProductsPage(logged_in_driver)
    detail_page = ProductDetailPage(logged_in_driver)

    products_page.open_first_product()
    assert detail_page.is_loaded()
    stale_title = detail_page.get_title_element()
    stale_back = detail_page.get_back_button()

    detail_page.back_via_device_button()
    assert products_page.is_loaded()

    with pytest.raises(StaleElementReferenceException):
        _ = stale_title.text
    with pytest.raises(StaleElementReferenceException):
        _ = stale_back.is_displayed()
