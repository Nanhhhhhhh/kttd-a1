"""
Học phần: Kiểm thử phần mềm – Thực hành kiểm thử tự động (INT1401)
Tuần 9: Chức năng 4 – Dữ liệu & trạng thái đặc biệt (Nhóm A1)
Chức năng: Màn giỏ hàng (YOUR CART) trên Swag Labs Android.

Các hàm / lớp bắt buộc theo phân công Team A1:
  1. AppiumBy.ACCESSIBILITY_ID
  2. find_elements
  3. text
  4. click
  5. WebDriverWait
  6. EC.visibility_of_element_located
  (+ 4.3 By XPath)
"""

import os
import unittest
from typing import List, Optional

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By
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

# Locator Accessibility ID & XPath trên Swag Labs
ACC_USERNAME = "test-Username"
ACC_PASSWORD = "test-Password"
ACC_LOGIN_BTN = "test-LOGIN"
ACC_PRODUCTS = "test-PRODUCTS"
ACC_ADD_TO_CART = "test-ADD TO CART"
ACC_CART = "test-Cart"
ACC_CART_CONTENT = "test-Cart Content"
ACC_ITEM = "test-Item"
ACC_REMOVE = "test-REMOVE"
ACC_CONTINUE_SHOPPING = "test-CONTINUE SHOPPING"
ACC_CHECKOUT = "test-CHECKOUT"
ACC_FIRST_NAME = "test-First Name"
ACC_CANCEL = "test-CANCEL"

XPATH_YOUR_CART_HEADER = "//android.widget.TextView[@text='YOUR CART']"
XPATH_CART_BADGE = (
    "//android.view.ViewGroup[@content-desc='test-Cart']//android.widget.TextView"
)
XPATH_CART_ITEM_TITLES = (
    "//android.view.ViewGroup[@content-desc='test-Description']/android.widget.TextView[1]"
)
XPATH_CART_ITEM_PRICES = (
    "//android.view.ViewGroup[@content-desc='test-Price']/android.widget.TextView[1]"
)
XPATH_CART_ITEM_AMOUNTS = (
    "//android.view.ViewGroup[@content-desc='test-Amount']/android.widget.TextView[1]"
)


class TestManGioHang(unittest.TestCase):
    """Bộ kiểm thử màn giỏ hàng YOUR CART trên Swag Labs Android (Nhóm A1)."""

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
        """Đóng phiên Appium sau khi chạy xong toàn bộ ca kiểm thử."""
        if cls.driver is not None:
            cls.driver.quit()
            cls.driver = None

    @classmethod
    def _login_to_products(cls) -> None:
        """Đăng nhập bằng standard_user và chờ màn PRODUCTS hiển thị."""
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

    def _open_cart(self) -> None:
        """Bấm biểu tượng giỏ hàng và chờ màn YOUR CART hiển thị hoàn toàn."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_CART))
        ).click()
        wait.until(EC.visibility_of_element_located((By.XPATH, XPATH_YOUR_CART_HEADER)))
        wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_CART_CONTENT)
            )
        )

    def _get_cart_badge_text(self) -> Optional[str]:
        """Lấy chuỗi số trên huy hiệu giỏ hàng, trả về None nếu giỏ đang trống."""
        badges = self.driver.find_elements(By.XPATH, XPATH_CART_BADGE)
        if not badges:
            return None
        return badges[0].text.strip()

    def _scroll_cart(self, direction: str = "down", percent: float = 0.85) -> bool:
        """Cuộn danh sách trong màn YOUR CART để tiếp cận các mục phía dưới hoặc nút hành động."""
        size = self.driver.get_window_size()
        return bool(
            self.driver.execute_script(
                "mobile: scrollGesture",
                {
                    "left": int(size["width"] * 0.1),
                    "top": int(size["height"] * 0.35),
                    "width": int(size["width"] * 0.8),
                    "height": int(size["height"] * 0.5),
                    "direction": direction,
                    "percent": percent,
                },
            )
        )

    def _scroll_to_cart_action(self, accessibility_id: str) -> None:
        """Cuộn xuống cho đến khi nút hành động (CONTINUE SHOPPING / CHECKOUT) hiển thị."""
        for _ in range(4):
            found = self.driver.find_elements(AppiumBy.ACCESSIBILITY_ID, accessibility_id)
            if found and found[0].is_displayed():
                return
            self._scroll_cart(direction="down", percent=0.9)

    def _collect_cart_titles(self) -> List[str]:
        """Đọc danh sách tên sản phẩm đang hiển thị trong YOUR CART bằng By.XPATH."""
        return [
            el.text.strip()
            for el in self.driver.find_elements(By.XPATH, XPATH_CART_ITEM_TITLES)
            if el.text.strip()
        ]

    def test_01_empty_cart_initial_state(self) -> None:
        """TC01 (Trạng thái biên): Mở YOUR CART khi chưa thêm sản phẩm phải hiển thị giỏ trống."""
        self._open_cart()

        # Kiểm tra không có phần tử test-Item và không có huy hiệu số lượng
        items = self.driver.find_elements(AppiumBy.ACCESSIBILITY_ID, ACC_ITEM)
        self.assertEqual(len(items), 0, f"Giỏ ban đầu phải trống, tìm thấy {len(items)} mục.")
        self.assertIsNone(self._get_cart_badge_text())
        self.driver.save_screenshot(os.path.join(OUTPUT_DIR, "tc01_empty_cart.png"))

        # Quay lại màn PRODUCTS để chuẩn bị cho các ca kiểm thử tiếp theo
        WebDriverWait(self.driver, DEFAULT_WAIT).until(
            EC.element_to_be_clickable(
                (AppiumBy.ACCESSIBILITY_ID, ACC_CONTINUE_SHOPPING)
            )
        ).click()
        WebDriverWait(self.driver, DEFAULT_WAIT).until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS))
        )

    def test_02_add_two_items_and_verify_cart_details(self) -> None:
        """TC02: Thêm 2 sản phẩm từ PRODUCTS và xác thực tên, số lượng, giá trong YOUR CART."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)

        # Thêm 2 sản phẩm đầu tiên trên màn PRODUCTS (Sauce Labs Backpack & Sauce Labs Bike Light)
        add_buttons = self.driver.find_elements(
            AppiumBy.ACCESSIBILITY_ID, ACC_ADD_TO_CART
        )
        self.assertGreaterEqual(len(add_buttons), 2)
        add_buttons[0].click()
        wait.until(lambda d: self._get_cart_badge_text() == "1")

        # Truy vấn lại nút ADD TO CART còn lại cho sản phẩm thứ 2
        remaining_add_buttons = self.driver.find_elements(
            AppiumBy.ACCESSIBILITY_ID, ACC_ADD_TO_CART
        )
        self.assertGreaterEqual(len(remaining_add_buttons), 1)
        remaining_add_buttons[0].click()
        wait.until(lambda d: self._get_cart_badge_text() == "2")

        # Mở màn YOUR CART và xác thực mục 1 ở đầu danh sách
        self._open_cart()
        titles_top = self._collect_cart_titles()
        prices_top = [
            el.text.strip()
            for el in self.driver.find_elements(By.XPATH, XPATH_CART_ITEM_PRICES)
        ]
        amounts_top = [
            el.text.strip()
            for el in self.driver.find_elements(By.XPATH, XPATH_CART_ITEM_AMOUNTS)
        ]
        self.assertIn("Sauce Labs Backpack", titles_top)
        self.assertIn("$29.99", prices_top)
        self.assertIn("1", amounts_top)
        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc02_two_items_in_cart.png")
        )

        # Cuộn xuống kiểm tra mục thứ 2 trong giỏ hàng
        self._scroll_cart(direction="down", percent=0.9)
        titles_bottom = self._collect_cart_titles()
        prices_bottom = [
            el.text.strip()
            for el in self.driver.find_elements(By.XPATH, XPATH_CART_ITEM_PRICES)
        ]
        self.assertIn("Sauce Labs Bike Light", titles_bottom)
        self.assertIn("$9.99", prices_bottom)

        # Cuộn lại lên đầu giỏ hàng
        self._scroll_cart(direction="up", percent=1.0)

    def test_03_remove_one_item_from_cart_updates_badge_and_list(self) -> None:
        """TC03: Xóa sản phẩm đầu tiên trong YOUR CART, huy hiệu giảm từ 2 xuống 1."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)
        wait.until(EC.visibility_of_element_located((By.XPATH, XPATH_YOUR_CART_HEADER)))

        # Bấm REMOVE cho sản phẩm đầu tiên (Sauce Labs Backpack)
        remove_buttons = self.driver.find_elements(
            AppiumBy.ACCESSIBILITY_ID, ACC_REMOVE
        )
        self.assertGreaterEqual(len(remove_buttons), 1)
        remove_buttons[0].click()

        # Chờ huy hiệu giỏ hàng cập nhật xuống "1" và kiểm tra sản phẩm còn lại
        wait.until(lambda d: self._get_cart_badge_text() == "1")
        remaining_titles = self._collect_cart_titles()
        remaining_prices = [
            el.text.strip()
            for el in self.driver.find_elements(By.XPATH, XPATH_CART_ITEM_PRICES)
        ]
        self.assertNotIn("Sauce Labs Backpack", remaining_titles)
        self.assertEqual(remaining_titles, ["Sauce Labs Bike Light"])
        self.assertEqual(remaining_prices, ["$9.99"])
        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc03_after_remove_one.png")
        )

    def test_04_continue_shopping_preserves_cart_and_checkout_navigation(self) -> None:
        """TC04: Bấm CONTINUE SHOPPING bảo toàn giỏ hàng, sau đó điều hướng sang CHECKOUT."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)

        # Cuộn tới nút CONTINUE SHOPPING và quay về PRODUCTS
        self._scroll_to_cart_action(ACC_CONTINUE_SHOPPING)
        wait.until(
            EC.element_to_be_clickable(
                (AppiumBy.ACCESSIBILITY_ID, ACC_CONTINUE_SHOPPING)
            )
        ).click()
        wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS))
        )
        # Xác nhận số lượng giỏ hàng vẫn giữ nguyên là 1
        self.assertEqual(self._get_cart_badge_text(), "1")

        # Mở lại giỏ hàng, cuộn tới CHECKOUT và chuyển sang màn thông tin thanh toán
        self._open_cart()
        self._scroll_to_cart_action(ACC_CHECKOUT)
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_CHECKOUT))
        ).click()

        first_name_input = wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_FIRST_NAME)
            )
        )
        self.assertTrue(first_name_input.is_displayed())
        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc04_checkout_from_cart.png")
        )

        # Hủy thanh toán để quay về PRODUCTS
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_CANCEL))
        ).click()
        wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS))
        )

    def test_05_remove_last_item_leaves_empty_cart(self) -> None:
        """TC05 (Ca biên): Xóa sản phẩm cuối cùng trong YOUR CART đưa giỏ hàng về trạng thái rỗng."""
        wait = WebDriverWait(self.driver, DEFAULT_WAIT)
        self._open_cart()

        # Xóa sản phẩm cuối cùng
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_REMOVE))
        ).click()

        # Chờ đến khi không còn phần tử test-Item và huy hiệu giỏ hàng biến mất
        wait.until(
            lambda d: len(d.find_elements(AppiumBy.ACCESSIBILITY_ID, ACC_ITEM)) == 0
        )
        self.assertEqual(
            len(self.driver.find_elements(AppiumBy.ACCESSIBILITY_ID, ACC_REMOVE)), 0
        )
        self.assertIsNone(self._get_cart_badge_text())
        self.driver.save_screenshot(os.path.join(OUTPUT_DIR, "tc05_cart_cleared.png"))


if __name__ == "__main__":
    unittest.main()
