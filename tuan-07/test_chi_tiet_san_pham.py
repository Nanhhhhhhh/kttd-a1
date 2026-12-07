"""
Học phần: Kiểm thử phần mềm – Thực hành kiểm thử tự động (INT1401)
Tuần 7: Chờ đúng lúc (Waits) + Chức năng 2 (Nhóm A1)
Chức năng: Chi tiết sản phẩm & quay lại trên ứng dụng Android Swag Labs.

Các hàm / lớp bắt buộc theo phân công Team A1:
  1. click
  2. text
  3. back
  4. WebDriverWait
  5. mobile: scrollGesture
  6. AppiumBy.ANDROID_UIAUTOMATOR
  7. StaleElementReferenceException
"""

import os
import unittest
from typing import Optional

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import (
    StaleElementReferenceException,
    TimeoutException,
)
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Cấu hình Appium Server & ứng dụng Swag Labs
APPIUM_SERVER_URL = os.environ.get("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
APP_PACKAGE = "com.swaglabsmobileapp"
APP_ACTIVITY = "com.swaglabsmobileapp.MainActivity"
TEST_USERNAME = os.environ.get("SWAG_USERNAME", "standard_user")
TEST_PASSWORD = os.environ.get("SWAG_PASSWORD", "secret_sauce")

DEFAULT_WAIT = 15
NEGATIVE_WAIT = 2
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "anh")

# Locator chính trên Swag Labs
ACC_USERNAME = "test-Username"
ACC_PASSWORD = "test-Password"
ACC_LOGIN_BTN = "test-LOGIN"
ACC_PRODUCTS = "test-PRODUCTS"
ACC_ITEM_TITLE = "test-Item title"
ACC_PRICE = "test-Price"
ACC_BACK_TO_PRODUCTS = "test-BACK TO PRODUCTS"
ACC_DESCRIPTION = "test-Description"
ACC_ADD_TO_CART = "test-ADD TO CART"
ACC_REMOVE = "test-REMOVE"
ACC_CART = "test-Cart"

TARGET_SCROLL_PRODUCT = "Sauce Labs Onesie"
NON_EXISTENT_PRODUCT = "San Pham Khong Ton Tai 999"


class TestChiTietSanPham(unittest.TestCase):
    """Bộ kiểm thử chức năng Chi tiết sản phẩm & quay lại trên Swag Labs (Nhóm A1)."""

    driver: Optional[webdriver.Remote] = None

    @classmethod
    def setUpClass(cls) -> None:
        """Khởi tạo phiên Appium thật và đăng nhập vào màn hình PRODUCTS."""
        os.makedirs(OUTPUT_DIR, exist_ok=True)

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
        cls._login_to_products()

    @classmethod
    def tearDownClass(cls) -> None:
        """Đóng phiên Appium sau khi chạy xong toàn bộ bài kiểm thử."""
        if cls.driver is not None:
            cls.driver.quit()
            cls.driver = None

    @classmethod
    def _login_to_products(cls) -> None:
        """Đăng nhập bằng tài khoản standard_user và chờ màn PRODUCTS sẵn sàng."""
        wait = WebDriverWait(cls.driver, DEFAULT_WAIT)
        wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_USERNAME))
        ).send_keys(TEST_USERNAME)
        cls.driver.find_element(AppiumBy.ACCESSIBILITY_ID, ACC_PASSWORD).send_keys(
            TEST_PASSWORD
        )
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_LOGIN_BTN))
        ).click()
        wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS))
        )

    def _ensure_on_products_top(self) -> None:
        """Đảm bảo màn hình đang ở đầu danh sách PRODUCTS trước khi bắt đầu ca mới."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)
        back_buttons = self.driver.find_elements(
            AppiumBy.ACCESSIBILITY_ID, ACC_BACK_TO_PRODUCTS
        )
        if back_buttons:
            back_buttons[0].click()
            wait.until(
                EC.visibility_of_element_located(
                    (AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS)
                )
            )
        # Cuộn lên đầu danh sách PRODUCTS nếu đang ở phía dưới
        self._scroll_screen(direction="up", percent=1.0)

    def _scroll_screen(self, direction: str = "down", percent: float = 0.85) -> bool:
        """Cuộn màn hình bằng lệnh mobile: scrollGesture của UiAutomator2."""
        window_size = self.driver.get_window_size()
        return bool(
            self.driver.execute_script(
                "mobile: scrollGesture",
                {
                    "left": int(window_size["width"] * 0.1),
                    "top": int(window_size["height"] * 0.25),
                    "width": int(window_size["width"] * 0.8),
                    "height": int(window_size["height"] * 0.55),
                    "direction": direction,
                    "percent": percent,
                },
            )
        )

    def setUp(self) -> None:
        """Đưa ứng dụng về trạng thái đầu màn PRODUCTS trước mỗi ca kiểm thử."""
        self.assertIsNotNone(self.driver, "Appium driver chưa được khởi tạo.")
        self._ensure_on_products_top()

    def test_01_open_product_detail_and_verify_info(self) -> None:
        """TC01: Mở chi tiết sản phẩm đầu tiên và đối chiếu tên, mô tả, giá."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)

        # Lấy tên và giá trên màn PRODUCTS trước khi bấm mở chi tiết
        first_title_el = wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_ITEM_TITLE))
        )
        expected_name = first_title_el.text.strip()
        expected_price = self.driver.find_elements(
            AppiumBy.ACCESSIBILITY_ID, ACC_PRICE
        )[0].text.strip()

        # Bấm mở chi tiết sản phẩm
        first_title_el.click()
        wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_BACK_TO_PRODUCTS)
            )
        )

        # Dùng AppiumBy.ANDROID_UIAUTOMATOR tìm đúng tiêu đề sản phẩm trong màn chi tiết
        detail_title = wait.until(
            EC.visibility_of_element_located(
                (
                    AppiumBy.ANDROID_UIAUTOMATOR,
                    f'new UiSelector().text("{expected_name}")',
                )
            )
        )
        self.assertEqual(detail_title.text.strip(), expected_name)

        # Cuộn xuống bằng mobile: scrollGesture để hiển thị giá và nút ADD TO CART
        self._scroll_screen(direction="down", percent=1.0)
        detail_price = wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRICE))
        )
        self.assertEqual(
            detail_price.text.strip(),
            expected_price,
            f"Giá chi tiết ({detail_price.text}) không khớp màn danh sách ({expected_price}).",
        )

        # Xác nhận mô tả sản phẩm tồn tại và không rỗng
        desc_texts = self.driver.find_elements(
            AppiumBy.XPATH,
            f"//android.view.ViewGroup[@content-desc='{ACC_DESCRIPTION}']/android.widget.TextView",
        )
        self.assertGreaterEqual(len(desc_texts), 2)
        self.assertTrue(len(desc_texts[1].text.strip()) > 10)

        self.driver.save_screenshot(os.path.join(OUTPUT_DIR, "tc01_product_detail.png"))

    def test_02_scroll_to_item_and_add_to_cart_from_detail(self) -> None:
        """TC02: Cuộn tìm sản phẩm ở cuối danh sách bằng UiScrollable và thêm giỏ hàng từ màn chi tiết."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)

        # Dùng AppiumBy.ANDROID_UIAUTOMATOR với UiScrollable để cuộn tới sản phẩm mục tiêu
        scrollable_expr = (
            'new UiScrollable(new UiSelector().scrollable(true))'
            f'.scrollIntoView(new UiSelector().text("{TARGET_SCROLL_PRODUCT}"))'
        )
        target_el = wait.until(
            EC.element_to_be_clickable((AppiumBy.ANDROID_UIAUTOMATOR, scrollable_expr))
        )
        self.assertEqual(target_el.text.strip(), TARGET_SCROLL_PRODUCT)
        target_el.click()

        # Chờ màn chi tiết xuất hiện rồi cuộn xuống nút ADD TO CART bằng mobile: scrollGesture
        wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_BACK_TO_PRODUCTS)
            )
        )
        self._scroll_screen(direction="down", percent=1.0)

        detail_price = wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRICE))
        )
        self.assertEqual(detail_price.text.strip(), "$7.99")

        add_btn = wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_ADD_TO_CART))
        )
        add_btn.click()

        # Xác nhận nút chuyển thành REMOVE và huy hiệu giỏ hàng hiển thị 1
        remove_btn = wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_REMOVE))
        )
        cart_badge = wait.until(
            EC.visibility_of_element_located(
                (
                    AppiumBy.XPATH,
                    f"//android.view.ViewGroup[@content-desc='{ACC_CART}']//android.widget.TextView",
                )
            )
        )
        self.assertEqual(cart_badge.text.strip(), "1")
        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc02_detail_add_to_cart.png")
        )

        # Dọn trạng thái giỏ hàng để không ảnh hưởng các bài test sau
        remove_btn.click()
        wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_ADD_TO_CART))
        )

    def test_03_back_to_products_via_button_and_device_back(self) -> None:
        """TC03: Kiểm thử quay lại màn PRODUCTS bằng cả nút BACK TO PRODUCTS và driver.back()."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)

        # Cách 1: Quay lại bằng nút BACK TO PRODUCTS trên giao diện
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_ITEM_TITLE))
        ).click()
        back_btn = wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_BACK_TO_PRODUCTS))
        )
        back_btn.click()
        wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS))
        )

        # Cách 2: Mở lại chi tiết và gọi driver.back() (Mục 3.6 History and location)
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_ITEM_TITLE))
        ).click()
        wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_BACK_TO_PRODUCTS)
            )
        )
        self.driver.back()

        products_container = wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS))
        )
        self.assertTrue(
            products_container.is_displayed(),
            "driver.back() không đưa ứng dụng quay lại màn PRODUCTS.",
        )
        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc03_back_navigation.png")
        )

    def test_04_stale_element_after_navigation(self) -> None:
        """TC04: Kiểm chứng StaleElementReferenceException khi màn Chi tiết bị hủy sau driver.back()."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)

        # Mở màn Chi tiết sản phẩm và giữ tham chiếu tới nút BACK TO PRODUCTS + tiêu đề chi tiết
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_ITEM_TITLE))
        ).click()
        stale_back_btn = wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_BACK_TO_PRODUCTS))
        )
        stale_detail_title = wait.until(
            EC.visibility_of_element_located(
                (
                    AppiumBy.XPATH,
                    f"//android.view.ViewGroup[@content-desc='{ACC_DESCRIPTION}']/android.widget.TextView[1]",
                )
            )
        )
        original_name = stale_detail_title.text.strip()

        # Quay lại màn PRODUCTS khiến React Navigation hủy (unmount) toàn bộ cây phần tử màn Chi tiết
        self.driver.back()
        wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS))
        )

        # Truy cập lại phần tử đã bị hủy bắt buộc ném StaleElementReferenceException
        with self.assertRaises(StaleElementReferenceException):
            _ = stale_detail_title.text
        with self.assertRaises(StaleElementReferenceException):
            _ = stale_back_btn.is_displayed()

        # Truy vấn lại (re-locate) phần tử mới trên màn PRODUCTS để chứng minh phục hồi an toàn
        fresh_title_element = wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_ITEM_TITLE))
        )
        self.assertEqual(fresh_title_element.text.strip(), original_name)
        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc04_stale_element_exception.png")
        )

    def test_05_nonexistent_product_with_uiautomator_raises_timeout(self) -> None:
        """TC05 (Ca tiêu cực): Tìm sản phẩm không tồn tại bằng ANDROID_UIAUTOMATOR phải ném TimeoutException."""
        short_wait = WebDriverWait(self.driver, NEGATIVE_WAIT)
        with self.assertRaises(TimeoutException):
            short_wait.until(
                EC.visibility_of_element_located(
                    (
                        AppiumBy.ANDROID_UIAUTOMATOR,
                        f'new UiSelector().text("{NON_EXISTENT_PRODUCT}")',
                    )
                )
            )
        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc05_invalid_product_timeout.png")
        )


if __name__ == "__main__":
    unittest.main()
