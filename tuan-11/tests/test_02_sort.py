"""Bộ kiểm thử Chức năng 1 – Sắp xếp sản phẩm (ProductsPage – Tuần 6 tái cấu trúc POM)."""

import pytest
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC

from conftest import OUTPUT_DIR
from locators import ProductsLocators
from pages import ProductsPage


def test_sort_by_name_az_and_za(logged_in_driver) -> None:
    """Kiểm tra sắp xếp theo tên tăng dần A-Z và giảm dần Z-A qua ProductsPage."""
    products_page = ProductsPage(logged_in_driver)

    products_page.select_sort_option("Name (A to Z)")
    names_az = products_page.get_visible_titles()
    assert len(names_az) >= 2
    assert names_az == sorted(names_az)
    assert names_az[0] == "Sauce Labs Backpack"

    products_page.select_sort_option("Name (Z to A)")
    names_za = products_page.get_visible_titles()
    assert len(names_za) >= 2
    assert names_za == sorted(names_za, reverse=True)
    assert names_za[0] == "Test.allTheThings() T-Shirt (Red)"
    products_page.save_screenshot(OUTPUT_DIR, "pom_02_sort_name.png")


def test_sort_by_price_low_to_high_and_high_to_low(logged_in_driver) -> None:
    """Kiểm tra sắp xếp theo giá tăng dần ($7.99) và giảm dần ($49.99) qua ProductsPage."""
    products_page = ProductsPage(logged_in_driver)

    products_page.select_sort_option("Price (low to high)")
    prices_asc = products_page.get_visible_prices()
    assert len(prices_asc) >= 2
    assert prices_asc == sorted(prices_asc)
    assert prices_asc[0] == 7.99

    products_page.select_sort_option("Price (high to low)")
    prices_desc = products_page.get_visible_prices()
    assert len(prices_desc) >= 2
    assert prices_desc == sorted(prices_desc, reverse=True)
    assert prices_desc[0] == 49.99
    products_page.save_screenshot(OUTPUT_DIR, "pom_02_sort_price.png")


def test_wait_nonexistent_locator_raises_timeout(logged_in_driver) -> None:
    """Ca ngoại lệ: Chờ phần tử không tồn tại bằng WebDriverWait ngắn phải ném TimeoutException."""
    products_page = ProductsPage(logged_in_driver)
    with pytest.raises(TimeoutException):
        products_page.wait(2).until(
            EC.visibility_of_element_located(ProductsLocators.NON_EXISTENT)
        )
