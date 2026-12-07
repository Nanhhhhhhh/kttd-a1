"""
Tuần 11 – Cấu hình pytest fixture dùng chung cho bộ kiểm thử Page Object Model.
Đảm bảo mỗi module kiểm thử khởi tạo phiên Appium sạch, không dùng mock hay time.sleep.
"""

import os
import subprocess
import sys
from typing import Generator

import pytest
from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.webdriver import WebDriver

# Đưa thư mục tuan-11 vào sys.path để import sạch `locators` và `pages.*`
TUAN_11_DIR = os.path.dirname(os.path.abspath(__file__))
if TUAN_11_DIR not in sys.path:
    sys.path.insert(0, TUAN_11_DIR)

from pages import LoginPage, ProductsPage  # noqa: E402

APPIUM_SERVER_URL = os.environ.get("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
APP_PACKAGE = "com.swaglabsmobileapp"
APP_ACTIVITY = "com.swaglabsmobileapp.MainActivity"
TEST_USERNAME = os.environ.get("SWAG_USERNAME", "standard_user")
TEST_PASSWORD = os.environ.get("SWAG_PASSWORD", "secret_sauce")
OUTPUT_DIR = os.path.join(TUAN_11_DIR, "anh")


def set_fix_to_user_rotation(enabled: bool) -> None:
    """Bật hoặc tắt chế độ cho phép xoay màn hình hệ thống Android qua adb wm."""
    mode = "enabled" if enabled else "disabled"
    subprocess.run(
        ["adb", "shell", "wm", "set-fix-to-user-rotation", mode],
        check=True,
        capture_output=True,
        text=True,
    )


def _create_appium_driver(auto_grant_permissions: bool = False) -> WebDriver:
    """Tạo phiên Appium kết nối thật tới máy ảo Android chạy Swag Labs."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    options = UiAutomator2Options()
    options.platform_name = "Android"
    options.automation_name = "UiAutomator2"
    options.app_package = APP_PACKAGE
    options.app_activity = APP_ACTIVITY
    options.no_reset = False
    options.auto_grant_permissions = auto_grant_permissions
    return webdriver.Remote(command_executor=APPIUM_SERVER_URL, options=options)


@pytest.fixture(scope="module")
def app_driver() -> Generator[WebDriver, None, None]:
    """Fixture cấp phiên Appium sạch ở màn hình Đăng nhập (dùng cho test Login & Orientation)."""
    driver = _create_appium_driver(auto_grant_permissions=False)
    try:
        yield driver
    finally:
        driver.quit()


@pytest.fixture(scope="module")
def logged_in_driver() -> Generator[WebDriver, None, None]:
    """Fixture cấp phiên Appium đã đăng nhập sẵn bằng standard_user tại màn PRODUCTS."""
    driver = _create_appium_driver(auto_grant_permissions=False)
    try:
        login_page = LoginPage(driver)
        login_page.login(TEST_USERNAME, TEST_PASSWORD)
        products_page = ProductsPage(driver)
        assert products_page.is_loaded()
        yield driver
    finally:
        driver.quit()


@pytest.fixture(scope="module")
def rotation_driver() -> Generator[WebDriver, None, None]:
    """Fixture cấp phiên Appium chuyên biệt cho kiểm thử xoay màn hình, luôn trả về PORTRAIT."""
    set_fix_to_user_rotation(True)
    driver = _create_appium_driver(auto_grant_permissions=False)
    driver.orientation = "PORTRAIT"
    try:
        yield driver
    finally:
        try:
            set_fix_to_user_rotation(True)
            driver.orientation = "PORTRAIT"
        finally:
            driver.quit()
            set_fix_to_user_rotation(False)
