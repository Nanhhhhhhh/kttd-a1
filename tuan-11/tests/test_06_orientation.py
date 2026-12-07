"""Bộ kiểm thử Chức năng 5 – Xoay màn hình Portrait / Landscape (Tuần 10 tái cấu trúc POM)."""

import pytest
from selenium.common.exceptions import InvalidElementStateException

from conftest import (
    OUTPUT_DIR,
    TEST_PASSWORD,
    TEST_USERNAME,
    set_fix_to_user_rotation,
)
from pages import LoginPage, ProductDetailPage, ProductsPage


def test_portrait_and_landscape_products_geometry(rotation_driver) -> None:
    """Kiểm chứng get_window_size(), size và location của PRODUCTS ở PORTRAIT và LANDSCAPE."""
    login_page = LoginPage(rotation_driver)
    products_page = ProductsPage(rotation_driver)

    # Chiều dọc PORTRAIT
    portrait_size = products_page.rotate_and_wait("PORTRAIT")
    assert portrait_size["width"] < portrait_size["height"]
    login_page.login(TEST_USERNAME, TEST_PASSWORD)
    assert products_page.is_loaded()
    assert products_page.get_container().size["width"] == portrait_size["width"]

    # Chiều ngang LANDSCAPE: Activity bị tạo lại nên đăng nhập lại trong LANDSCAPE để đo PRODUCTS
    landscape_size = products_page.rotate_and_wait("LANDSCAPE")
    assert landscape_size["width"] == portrait_size["height"]
    assert landscape_size["height"] == portrait_size["width"]
    assert login_page.is_loaded()

    login_page.login(TEST_USERNAME, TEST_PASSWORD)
    assert products_page.is_loaded()
    container = products_page.get_container()
    assert container.location["x"] > 0
    assert container.size["width"] < portrait_size["width"]
    products_page.save_screenshot(OUTPUT_DIR, "pom_06_products_landscape.png")


def test_detail_screen_geometry_changes_across_orientations(rotation_driver) -> None:
    """Đối chiếu kích thước nút BACK TO PRODUCTS trên màn Chi tiết giữa LANDSCAPE và PORTRAIT."""
    login_page = LoginPage(rotation_driver)
    products_page = ProductsPage(rotation_driver)
    detail_page = ProductDetailPage(rotation_driver)

    # Đang ở PRODUCTS chiều LANDSCAPE -> cuộn nhẹ mở chi tiết sản phẩm
    container = products_page.get_container()
    rotation_driver.execute_script(
        "mobile: scrollGesture",
        {
            "left": container.location["x"] + 10,
            "top": container.location["y"] + 10,
            "width": max(container.size["width"] - 20, 40),
            "height": max(container.size["height"] - 20, 60),
            "direction": "down",
            "percent": 1.0,
        },
    )
    products_page.open_first_product()
    assert detail_page.is_loaded()
    landscape_width = detail_page.get_back_button().size["width"]

    # Xoay về PORTRAIT, đăng nhập và đo lại chiều rộng nút BACK TO PRODUCTS
    products_page.rotate_and_wait("PORTRAIT")
    login_page.login(TEST_USERNAME, TEST_PASSWORD)
    assert products_page.is_loaded()
    products_page.open_first_product()
    assert detail_page.is_loaded()
    portrait_width = detail_page.get_back_button().size["width"]
    assert portrait_width > landscape_width
    detail_page.save_screenshot(OUTPUT_DIR, "pom_06_detail_portrait.png")


def test_manifest_portrait_lock_raises_invalid_state(rotation_driver) -> None:
    """Ca tiêu cực: Khi tắt fix-to-user-rotation, Swag Labs khóa Portrait và ném InvalidElementStateException."""
    products_page = ProductsPage(rotation_driver)
    products_page.rotate_and_wait("PORTRAIT")
    set_fix_to_user_rotation(False)
    try:
        with pytest.raises(InvalidElementStateException):
            rotation_driver.orientation = "LANDSCAPE"
        assert rotation_driver.orientation == "PORTRAIT"
    finally:
        set_fix_to_user_rotation(True)
