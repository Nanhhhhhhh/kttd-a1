"""Bộ kiểm thử Đăng nhập (LoginPage – 3 kịch bản: bỏ trống mật khẩu, tài khoản bị khóa, đăng nhập đúng)."""

from conftest import OUTPUT_DIR, TEST_PASSWORD, TEST_USERNAME
from pages import LoginPage, ProductsPage


def test_login_empty_password_shows_required_error(app_driver) -> None:
    """Ca tiêu cực 1: Bỏ trống mật khẩu phải hiển thị thông báo 'Password is required'."""
    login_page = LoginPage(app_driver)
    assert login_page.is_loaded()
    login_page.login(TEST_USERNAME, "")
    error_text = login_page.get_error_message()
    assert "Password is required" in error_text
    login_page.save_screenshot(OUTPUT_DIR, "pom_01_login_empty_pass.png")


def test_login_locked_out_user_shows_locked_error(app_driver) -> None:
    """Ca tiêu cực 2: Tài khoản locked_out_user phải hiển thị thông báo tài khoản bị khóa."""
    login_page = LoginPage(app_driver)
    login_page.login("locked_out_user", TEST_PASSWORD)
    error_text = login_page.get_error_message()
    assert "locked out" in error_text.lower()
    login_page.save_screenshot(OUTPUT_DIR, "pom_01_login_locked.png")


def test_login_standard_user_opens_products_screen(app_driver) -> None:
    """Ca tích cực: Đăng nhập bằng standard_user / secret_sauce phải vào màn PRODUCTS."""
    login_page = LoginPage(app_driver)
    login_page.login(TEST_USERNAME, TEST_PASSWORD)
    products_page = ProductsPage(app_driver)
    assert products_page.is_loaded()
    products_page.save_screenshot(OUTPUT_DIR, "pom_01_login_success.png")
