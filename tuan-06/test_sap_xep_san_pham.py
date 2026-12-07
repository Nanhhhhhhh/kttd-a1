"""
Học phần: Kiểm thử phần mềm – Thực hành kiểm thử tự động (INT1401)
Tuần 6: Báo cáo chuyên đề tài liệu + Chức năng 1 (Nhóm A1)
Chức năng: Sắp xếp sản phẩm (Product Sorting) trên màn hình PRODUCTS – Swag Labs Android.

Các hàm / lớp bắt buộc theo phân công Team A1:
  1. webdriver.Remote
  2. AppiumBy.ACCESSIBILITY_ID
  3. WebDriverWait
  4. EC.visibility_of_element_located
  5. EC.element_to_be_clickable
  6. implicitly_wait
  7. find_elements
  8. TimeoutException
"""

import os
import unittest
from typing import List, Optional

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Cấu hình kết nối Appium Server và ứng dụng Swag Labs
APPIUM_SERVER_URL = os.environ.get("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
APP_PACKAGE = "com.swaglabsmobileapp"
APP_ACTIVITY = "com.swaglabsmobileapp.MainActivity"
TEST_USERNAME = os.environ.get("SWAG_USERNAME", "standard_user")
TEST_PASSWORD = os.environ.get("SWAG_PASSWORD", "secret_sauce")

# Hằng số thời gian chờ (giây)
DEFAULT_EXPLICIT_WAIT = 15
DEFAULT_IMPLICIT_WAIT = 3
NEGATIVE_EXPLICIT_WAIT = 2

# Locator Accessibility ID trên ứng dụng Swag Labs
ACC_USERNAME = "test-Username"
ACC_PASSWORD = "test-Password"
ACC_LOGIN_BTN = "test-LOGIN"
ACC_PRODUCTS_CONTAINER = "test-PRODUCTS"
ACC_MODAL_SELECTOR = "test-Modal Selector Button"
ACC_ITEM_TITLE = "test-Item title"
ACC_ITEM_PRICE = "test-Price"
ACC_NON_EXISTENT = "test-NonExistentElement"

# Nhãn tùy chọn sắp xếp trong Modal Selector
SORT_NAME_AZ = "Name (A to Z)"
SORT_NAME_ZA = "Name (Z to A)"
SORT_PRICE_LOW_HIGH = "Price (low to high)"
SORT_PRICE_HIGH_LOW = "Price (high to low)"

OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "anh")


class TestSapXepSanPham(unittest.TestCase):
    """Bộ kiểm thử chức năng Sắp xếp sản phẩm trên Swag Labs Android (Nhóm A1)."""

    driver: Optional[webdriver.Remote] = None

    @classmethod
    def setUpClass(cls) -> None:
        """Khởi tạo phiên Appium thật bằng webdriver.Remote và đăng nhập vào màn PRODUCTS."""
        os.makedirs(OUTPUT_DIR, exist_ok=True)

        options = UiAutomator2Options()
        options.platform_name = "Android"
        options.automation_name = "UiAutomator2"
        options.app_package = APP_PACKAGE
        options.app_activity = APP_ACTIVITY
        options.no_reset = False

        # Khởi tạo kết nối trực tiếp tới Appium Server (không sử dụng mock)
        cls.driver = webdriver.Remote(
            command_executor=APPIUM_SERVER_URL,
            options=options,
        )

        # Chờ màn hình đăng nhập hiển thị rồi thực hiện đăng nhập
        wait = WebDriverWait(cls.driver, DEFAULT_EXPLICIT_WAIT)
        username_input = wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_USERNAME))
        )
        username_input.send_keys(TEST_USERNAME)
        cls.driver.find_element(AppiumBy.ACCESSIBILITY_ID, ACC_PASSWORD).send_keys(
            TEST_PASSWORD
        )
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_LOGIN_BTN))
        ).click()

        # Chờ màn hình PRODUCTS xuất hiện hoàn toàn trước khi chạy các ca kiểm thử
        wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_PRODUCTS_CONTAINER)
            )
        )

    @classmethod
    def tearDownClass(cls) -> None:
        """Đóng phiên Appium sau khi chạy xong toàn bộ bộ kiểm thử."""
        if cls.driver is not None:
            cls.driver.quit()
            cls.driver = None

    def setUp(self) -> None:
        """Thiết lập Implicit Wait mặc định trước mỗi ca kiểm thử."""
        self.assertIsNotNone(self.driver, "Phiên Appium chưa được khởi tạo.")
        self.driver.implicitly_wait(DEFAULT_IMPLICIT_WAIT)

    def _select_sort_option(self, option_text: str) -> None:
        """Mở hộp thoại sắp xếp và chọn tiêu chí sắp xếp theo văn bản hiển thị."""
        wait = WebDriverWait(self.driver, DEFAULT_EXPLICIT_WAIT)

        # Chờ nút mở hộp thoại sắp xếp có thể bấm được rồi click
        sort_button = wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_MODAL_SELECTOR))
        )
        sort_button.click()

        # Chờ tùy chọn mong muốn trong modal có thể bấm được rồi click
        option_locator = (AppiumBy.XPATH, f"//*[@text='{option_text}']")
        option_element = wait.until(EC.element_to_be_clickable(option_locator))
        option_element.click()

        # Chờ hộp thoại sắp xếp đóng hoàn toàn và danh sách sản phẩm hiển thị lại
        wait.until(EC.invisibility_of_element_located(option_locator))
        wait.until(
            EC.visibility_of_element_located((AppiumBy.ACCESSIBILITY_ID, ACC_ITEM_TITLE))
        )

    def _get_visible_product_names(self) -> List[str]:
        """Lấy danh sách tên sản phẩm đang hiển thị bằng find_elements."""
        elements = self.driver.find_elements(AppiumBy.ACCESSIBILITY_ID, ACC_ITEM_TITLE)
        return [elem.text.strip() for elem in elements if elem.text.strip()]

    def _get_visible_product_prices(self) -> List[float]:
        """Lấy danh sách giá sản phẩm đang hiển thị và chuyển đổi sang số thực."""
        elements = self.driver.find_elements(AppiumBy.ACCESSIBILITY_ID, ACC_ITEM_PRICE)
        return [
            float(elem.text.replace("$", "").strip())
            for elem in elements
            if elem.text.strip()
        ]

    def test_01_sort_name_az(self) -> None:
        """TC01: Sắp xếp sản phẩm theo Tên tăng dần từ A đến Z."""
        self._select_sort_option(SORT_NAME_AZ)

        product_names = self._get_visible_product_names()
        self.assertGreaterEqual(
            len(product_names), 2, "Cần hiển thị ít nhất 2 sản phẩm để kiểm tra sắp xếp."
        )
        self.assertEqual(
            product_names,
            sorted(product_names),
            f"Danh sách tên chưa được sắp xếp A-Z: {product_names}",
        )
        self.assertEqual(
            product_names[0],
            "Sauce Labs Backpack",
            f"Sản phẩm đầu tiên khi xếp A-Z phải là Sauce Labs Backpack, nhận được: {product_names[0]}",
        )
        self.driver.save_screenshot(os.path.join(OUTPUT_DIR, "tc01_sort_az.png"))

    def test_02_sort_name_za(self) -> None:
        """TC02: Sắp xếp sản phẩm theo Tên giảm dần từ Z đến A."""
        self._select_sort_option(SORT_NAME_ZA)

        product_names = self._get_visible_product_names()
        self.assertGreaterEqual(
            len(product_names), 2, "Cần hiển thị ít nhất 2 sản phẩm để kiểm tra sắp xếp."
        )
        self.assertEqual(
            product_names,
            sorted(product_names, reverse=True),
            f"Danh sách tên chưa được sắp xếp Z-A: {product_names}",
        )
        self.assertEqual(
            product_names[0],
            "Test.allTheThings() T-Shirt (Red)",
            f"Sản phẩm đầu tiên khi xếp Z-A không khớp: {product_names[0]}",
        )
        self.driver.save_screenshot(os.path.join(OUTPUT_DIR, "tc02_sort_za.png"))

    def test_03_sort_price_low_to_high(self) -> None:
        """TC03: Sắp xếp sản phẩm theo Giá tăng dần từ thấp đến cao."""
        self._select_sort_option(SORT_PRICE_LOW_HIGH)

        prices = self._get_visible_product_prices()
        self.assertGreaterEqual(
            len(prices), 2, "Cần hiển thị ít nhất 2 giá sản phẩm để kiểm tra sắp xếp."
        )
        self.assertEqual(
            prices,
            sorted(prices),
            f"Danh sách giá chưa tăng dần: {prices}",
        )
        self.assertEqual(
            prices[0],
            7.99,
            f"Giá rẻ nhất đầu danh sách phải là $7.99, nhận được: ${prices[0]}",
        )
        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc03_sort_price_low_high.png")
        )

    def test_04_sort_price_high_to_low(self) -> None:
        """TC04: Sắp xếp sản phẩm theo Giá giảm dần từ cao đến thấp."""
        self._select_sort_option(SORT_PRICE_HIGH_LOW)

        prices = self._get_visible_product_prices()
        self.assertGreaterEqual(
            len(prices), 2, "Cần hiển thị ít nhất 2 giá sản phẩm để kiểm tra sắp xếp."
        )
        self.assertEqual(
            prices,
            sorted(prices, reverse=True),
            f"Danh sách giá chưa giảm dần: {prices}",
        )
        self.assertEqual(
            prices[0],
            49.99,
            f"Giá cao nhất đầu danh sách phải là $49.99, nhận được: ${prices[0]}",
        )
        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc04_sort_price_high_low.png")
        )

    def test_05_explicit_wait_visibility(self) -> None:
        """TC05: Kiểm tra cơ chế Explicit Wait với EC.visibility_of_element_located."""
        wait = WebDriverWait(self.driver, DEFAULT_EXPLICIT_WAIT)
        sort_button = wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_MODAL_SELECTOR)
            )
        )
        self.assertTrue(
            sort_button.is_displayed(),
            "Nút mở hộp thoại sắp xếp không hiển thị sau Explicit Wait.",
        )
        self.driver.save_screenshot(os.path.join(OUTPUT_DIR, "tc05_explicit_wait.png"))

    def test_06_handle_timeout_exception(self) -> None:
        """TC06: Kiểm tra ngoại lệ TimeoutException khi chờ phần tử không tồn tại."""
        # Tắt tạm Implicit Wait để tránh cộng dồn thời gian chờ với Explicit Wait (tránh Mixing Waits)
        self.driver.implicitly_wait(0)
        try:
            short_wait = WebDriverWait(self.driver, NEGATIVE_EXPLICIT_WAIT)
            with self.assertRaises(TimeoutException):
                short_wait.until(
                    EC.visibility_of_element_located(
                        (AppiumBy.ACCESSIBILITY_ID, ACC_NON_EXISTENT)
                    )
                )
        finally:
            self.driver.implicitly_wait(DEFAULT_IMPLICIT_WAIT)

        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc06_timeout_exception.png")
        )


if __name__ == "__main__":
    unittest.main()
