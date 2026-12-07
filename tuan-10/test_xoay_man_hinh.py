"""
Học phần: Kiểm thử phần mềm – Thực hành kiểm thử tự động (INT1401)
Tuần 10: Chức năng 5 – Tương tác nâng cao với thiết bị (Nhóm A1)
Chức năng: Xoay màn hình (Portrait / Landscape) trên Swag Labs Android – PRODUCTS & Chi tiết.

Các hàm / lớp bắt buộc theo phân công Team A1:
  1. orientation
  2. get_window_size
  3. size
  4. location
  5. save_screenshot
  6. WebDriverWait
"""

import os
import subprocess
import unittest
from typing import Optional

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import InvalidElementStateException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Cấu hình Appium Server & ứng dụng Swag Labs
APPIUM_SERVER_URL = os.environ.get("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
APP_PACKAGE = "com.swaglabsmobileapp"
APP_ACTIVITY = "com.swaglabsmobileapp.MainActivity"
TEST_USERNAME = os.environ.get("SWAG_USERNAME", "standard_user")
TEST_PASSWORD = os.environ.get("SWAG_PASSWORD", "secret_sauce")

DEFAULT_WAIT = 15
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "anh")

# Locator trên Swag Labs
ACC_LOGIN_CONTAINER = "test-Login"
ACC_USERNAME = "test-Username"
ACC_PASSWORD = "test-Password"
ACC_LOGIN_BTN = "test-LOGIN"
ACC_PRODUCTS = "test-PRODUCTS"
ACC_MODAL_SELECTOR = "test-Modal Selector Button"
ACC_ITEM_TITLE = "test-Item title"
ACC_BACK_TO_PRODUCTS = "test-BACK TO PRODUCTS"


class TestXoayManHinh(unittest.TestCase):
    """Bộ kiểm thử xoay màn hình Portrait / Landscape trên Swag Labs Android (Nhóm A1)."""

    driver: Optional[webdriver.Remote] = None

    @classmethod
    def _set_fix_to_user_rotation(cls, enabled: bool) -> None:
        """Bật hoặc tắt chế độ ép xoay màn hình hệ thống Android qua adb wm."""
        mode = "enabled" if enabled else "disabled"
        subprocess.run(
            ["adb", "shell", "wm", "set-fix-to-user-rotation", mode],
            check=True,
            capture_output=True,
            text=True,
        )

    @classmethod
    def setUpClass(cls) -> None:
        """Khởi tạo phiên Appium thật và đặt chiều dọc chuẩn PORTRAIT."""
        os.makedirs(OUTPUT_DIR, exist_ok=True)
        cls._set_fix_to_user_rotation(True)

        options = UiAutomator2Options()
        options.platform_name = "Android"
        options.automation_name = "UiAutomator2"
        options.app_package = APP_PACKAGE
        options.app_activity = APP_ACTIVITY
        options.no_reset = False

        cls.driver = webdriver.Remote(
            command_executor=APPIUM_SERVER_URL,
            options=options,
        )
        cls.driver.orientation = "PORTRAIT"

    @classmethod
    def tearDownClass(cls) -> None:
        """Khôi phục hướng PORTRAIT, trả cài đặt hệ thống về mặc định và đóng phiên Appium."""
        try:
            if cls.driver is not None:
                try:
                    cls._set_fix_to_user_rotation(True)
                    cls.driver.orientation = "PORTRAIT"
                finally:
                    cls.driver.quit()
                    cls.driver = None
        finally:
            cls._set_fix_to_user_rotation(False)

    def _rotate_and_wait(self, target_orientation: str) -> dict:
        """Đổi hướng màn hình và dùng WebDriverWait chờ kích thước cửa sổ cập nhật tương ứng."""
        self.driver.orientation = target_orientation
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)
        if target_orientation == "LANDSCAPE":
            wait.until(
                lambda d: d.orientation == "LANDSCAPE"
                and d.get_window_size()["width"] > d.get_window_size()["height"]
            )
        else:
            wait.until(
                lambda d: d.orientation == "PORTRAIT"
                and d.get_window_size()["height"] > d.get_window_size()["width"]
            )
        return self.driver.get_window_size()

    def _login_in_current_orientation(self) -> None:
        """Đăng nhập vào Swag Labs ở chiều xoay hiện tại (tự cuộn tìm nút LOGIN nếu đang ở LANDSCAPE)."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)
        if self.driver.find_elements(AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS):
            return
        if self.driver.find_elements(AppiumBy.ACCESSIBILITY_ID, ACC_BACK_TO_PRODUCTS):
            self.driver.find_element(
                AppiumBy.ACCESSIBILITY_ID, ACC_BACK_TO_PRODUCTS
            ).click()
            wait.until(
                EC.visibility_of_element_located(
                    (AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS)
                )
            )
            return

        user_el = wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_USERNAME))
        )
        user_el.clear()
        user_el.send_keys(TEST_USERNAME)
        pass_el = self.driver.find_element(AppiumBy.ACCESSIBILITY_ID, ACC_PASSWORD)
        pass_el.clear()
        pass_el.send_keys(TEST_PASSWORD)

        # Ở chiều LANDSCAPE khung nhìn bị thu hẹp chiều cao nên cần cuộn xuống để bấm nút LOGIN
        if not self.driver.find_elements(AppiumBy.ACCESSIBILITY_ID, ACC_LOGIN_BTN):
            login_box = self.driver.find_element(
                AppiumBy.ACCESSIBILITY_ID, ACC_LOGIN_CONTAINER
            )
            box_loc = login_box.location
            box_size = login_box.size
            self.driver.execute_script(
                "mobile: scrollGesture",
                {
                    "left": box_loc["x"] + 10,
                    "top": box_loc["y"] + 40,
                    "width": max(box_size["width"] - 20, 40),
                    "height": max(box_size["height"] - 80, 80),
                    "direction": "down",
                    "percent": 1.0,
                },
            )

        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_LOGIN_BTN))
        ).click()
        wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS))
        )

    def setUp(self) -> None:
        """Đảm bảo thiết bị bật cho phép xoay và ở chiều PORTRAIT trước mỗi ca kiểm thử."""
        self.assertIsNotNone(self.driver, "Appium driver chưa được khởi tạo.")
        self._set_fix_to_user_rotation(True)
        if self.driver.orientation != "PORTRAIT":
            self._rotate_and_wait("PORTRAIT")

    def test_01_portrait_default_dimensions_and_element_geometry(self) -> None:
        """TC01: Kiểm tra kích thước cửa sổ và hình học phần tử ở chiều dọc PORTRAIT."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)
        self._login_in_current_orientation()

        self.assertEqual(self.driver.orientation, "PORTRAIT")
        win_size = self.driver.get_window_size()
        self.assertLess(
            win_size["width"],
            win_size["height"],
            f"Chiều dọc phải có width < height, nhận được: {win_size}",
        )

        # Đo size & location của khung PRODUCTS, nút bộ lọc và sản phẩm đầu tiên
        products_el = wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS))
        )
        sort_btn = wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_MODAL_SELECTOR)
            )
        )
        first_title = wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_ITEM_TITLE))
        )

        self.assertEqual(products_el.size["width"], win_size["width"])
        for elem in (sort_btn, first_title):
            el_size = elem.size
            el_loc = elem.location
            self.assertGreater(el_size["width"], 0)
            self.assertGreater(el_size["height"], 0)
            self.assertGreaterEqual(el_loc["x"], 0)
            self.assertLessEqual(el_loc["x"] + el_size["width"], win_size["width"])

        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc01_products_portrait.png")
        )

    def test_02_products_screen_in_landscape_letterbox_geometry(self) -> None:
        """TC02: Kiểm tra màn PRODUCTS ở chiều ngang LANDSCAPE, hoán đổi get_window_size và khung letterbox."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)
        portrait_size = self.driver.get_window_size()

        # Xoay sang LANDSCAPE và kiểm chứng hoán đổi chiều rộng / chiều cao
        landscape_size = self._rotate_and_wait("LANDSCAPE")
        self.assertEqual(self.driver.orientation, "LANDSCAPE")
        self.assertEqual(landscape_size["width"], portrait_size["height"])
        self.assertEqual(landscape_size["height"], portrait_size["width"])

        # Đăng nhập trực tiếp ở chiều ngang và kiểm tra hình học màn PRODUCTS
        self._login_in_current_orientation()
        products_el = wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS))
        )
        prod_loc = products_el.location
        prod_size = products_el.size

        # Android hiển thị ứng dụng khóa Portrait ở chế độ letterbox giữa màn hình ngang
        self.assertGreater(prod_loc["x"], 0)
        self.assertLess(prod_size["width"], portrait_size["width"])
        self.assertGreater(prod_size["height"], 0)
        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc02_products_landscape.png")
        )

    def test_03_product_detail_screen_in_landscape_and_portrait(self) -> None:
        """TC03: Đối chiếu kích thước & tọa độ nút BACK TO PRODUCTS trên màn Chi tiết ở LANDSCAPE vs PORTRAIT."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)

        # 1. Đo màn Chi tiết ở chiều ngang LANDSCAPE
        self._rotate_and_wait("LANDSCAPE")
        self._login_in_current_orientation()
        products_el = wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS))
        )
        # Cuộn nhẹ trong khung PRODUCTS để chạm vào tiêu đề sản phẩm đầu tiên
        self.driver.execute_script(
            "mobile: scrollGesture",
            {
                "left": products_el.location["x"] + 10,
                "top": products_el.location["y"] + 10,
                "width": max(products_el.size["width"] - 20, 40),
                "height": max(products_el.size["height"] - 20, 60),
                "direction": "down",
                "percent": 1.0,
            },
        )
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_ITEM_TITLE))
        ).click()
        back_landscape = wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_BACK_TO_PRODUCTS)
            )
        )
        landscape_back_width = back_landscape.size["width"]
        landscape_back_x = back_landscape.location["x"]
        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc03_detail_landscape.png")
        )

        # 2. Xoay về PORTRAIT, mở lại Chi tiết và đối chiếu sự mở rộng toàn chiều ngang
        self._rotate_and_wait("PORTRAIT")
        self._login_in_current_orientation()
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_ITEM_TITLE))
        ).click()
        back_portrait = wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_BACK_TO_PRODUCTS)
            )
        )
        self.assertGreater(back_portrait.size["width"], landscape_back_width)
        self.assertLess(back_portrait.location["x"], landscape_back_x)
        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc03_detail_portrait.png")
        )

    def test_04_mid_session_rotation_recreates_activity_and_resets_session(self) -> None:
        """TC04 (Phát hiện lỗi thực tế): Xoay ngang giữa phiên PRODUCTS khiến MainActivity khởi tạo lại và mất phiên."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)
        self._login_in_current_orientation()
        wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS))
        )

        # Xoay đột ngột sang LANDSCAPE khi đang ở màn PRODUCTS
        landscape_size = self._rotate_and_wait("LANDSCAPE")
        self.assertGreater(landscape_size["width"], landscape_size["height"])

        # Ghi nhận hành vi thực tế của Swag Labs v2.7.1: Activity bị recreate và đẩy về màn Đăng nhập
        login_username = wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_USERNAME))
        )
        self.assertTrue(login_username.is_displayed())
        # Ô Username co hẹp còn ~80px (so với 240px ở Portrait) gây cắt chữ giao diện
        self.assertLess(login_username.size["width"], 160)
        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc04_rotation_resets_to_login.png")
        )

    def test_05_rotation_locked_by_app_manifest_raises_invalid_state(self) -> None:
        """TC05 (Ca tiêu cực/ràng buộc): Khi tôn trọng AndroidManifest mặc định, Swag Labs khóa Portrait và ném InvalidElementStateException."""
        self._set_fix_to_user_rotation(False)
        try:
            with self.assertRaises(InvalidElementStateException):
                self.driver.orientation = "LANDSCAPE"
            self.assertEqual(self.driver.orientation, "PORTRAIT")
            self.driver.save_screenshot(
                os.path.join(OUTPUT_DIR, "tc05_rotation_locked_portrait.png")
            )
        finally:
            self._set_fix_to_user_rotation(True)


if __name__ == "__main__":
    unittest.main()
