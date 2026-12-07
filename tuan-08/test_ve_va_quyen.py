"""
Học phần: Kiểm thử phần mềm – Thực hành kiểm thử tự động (INT1401)
Tuần 8: API nâng cao + Chức năng 3 + Báo cáo HTML (Nhóm A1)
Chức năng: Màn DRAWING & hộp thoại quyền (Swag Labs – Menu → DRAWING).

Các hàm / lớp bắt buộc theo phân công Team A1:
  1. ActionBuilder
  2. PointerInput (touch)
  3. pointer_down
  4. move_to
  5. pointer_up
  6. execute_script (mobile: dragGesture)
  7. switch_to.alert
  8. screenshot (element)
"""

import os
import unittest
from typing import Optional

from appium import webdriver
from appium.options.android import UiAutomator2Options
from appium.webdriver.common.appiumby import AppiumBy
from selenium.common.exceptions import NoAlertPresentException, TimeoutException
from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

# Cấu hình Appium Server & ứng dụng Swag Labs
APPIUM_SERVER_URL = os.environ.get("APPIUM_SERVER_URL", "http://127.0.0.1:4723")
APP_PACKAGE = "com.swaglabsmobileapp"
APP_ACTIVITY = "com.swaglabsmobileapp.MainActivity"
TEST_USERNAME = os.environ.get("SWAG_USERNAME", "standard_user")
TEST_PASSWORD = os.environ.get("SWAG_PASSWORD", "secret_sauce")

DEFAULT_WAIT = 15
SHORT_WAIT = 2
OUTPUT_DIR = os.path.join(os.path.dirname(__file__), "anh")

# Locator trên Swag Labs
ACC_USERNAME = "test-Username"
ACC_PASSWORD = "test-Password"
ACC_LOGIN_BTN = "test-LOGIN"
ACC_PRODUCTS = "test-PRODUCTS"
ACC_MENU = "test-Menu"
ACC_DRAWING_MENU = "test-DRAWING"
ACC_DRAWING_SCREEN = "test-DRAWING-SCREEN"
ACC_CLEAR = "test-CLEAR"
ACC_SAVE = "test-SAVE"
XPATH_SIGNATURE_PAD = "//android.view.View[@resource-id='signature-pad']"


class TestDrawingVaQuyen(unittest.TestCase):
    """Bộ kiểm thử màn DRAWING (vẽ cảm ứng) & hộp thoại quyền Android (Nhóm A1)."""

    driver: Optional[webdriver.Remote] = None

    @classmethod
    def setUpClass(cls) -> None:
        """Khởi tạo phiên Appium thật với auto_grant_permissions=False và mở màn DRAWING."""
        os.makedirs(OUTPUT_DIR, exist_ok=True)

        options = UiAutomator2Options()
        options.platform_name = "Android"
        options.automation_name = "UiAutomator2"
        options.app_package = APP_PACKAGE
        options.app_activity = APP_ACTIVITY
        options.no_reset = False
        # Tắt tự động cấp quyền để kiểm thử thật hộp thoại xin quyền lưu trữ Android
        options.auto_grant_permissions = False

        cls.driver = webdriver.Remote(
            command_executor=APPIUM_SERVER_URL,
            options=options,
        )
        cls._login_and_open_drawing()

    @classmethod
    def tearDownClass(cls) -> None:
        """Đóng phiên Appium sau khi chạy xong toàn bộ ca kiểm thử."""
        if cls.driver is not None:
            cls.driver.quit()
            cls.driver = None

    @classmethod
    def _login_and_open_drawing(cls) -> None:
        """Đăng nhập và điều hướng Menu → DRAWING."""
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

        # Mở Menu trượt và chọn mục DRAWING
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_MENU))
        ).click()
        wait.until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_DRAWING_MENU))
        ).click()
        wait.until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_DRAWING_SCREEN)
            )
        )
        wait.until(
            EC.visibility_of_element_located((AppiumBy.XPATH, XPATH_SIGNATURE_PAD))
        )

    def _get_canvas(self) -> WebElement:
        """Lấy phần tử vùng vẽ signature-pad trên màn DRAWING."""
        return WebDriverWait(self.driver, DEFAULT_WAIT).until(
            EC.visibility_of_element_located((AppiumBy.XPATH, XPATH_SIGNATURE_PAD))
        )

    def _draw_z_with_action_builder(self, canvas: WebElement) -> None:
        """Vẽ nét chữ Z bằng W3C ActionBuilder + PointerInput(touch) với move_to/pointer_down/pointer_up."""
        touch_input = PointerInput(interaction.POINTER_TOUCH, "finger")
        actions = ActionBuilder(self.driver, mouse=touch_input)
        actions.pointer_action.move_to(canvas, -60, -60)
        actions.pointer_action.pointer_down()
        actions.pointer_action.move_to(canvas, 60, -60)
        actions.pointer_action.move_to(canvas, -60, 40)
        actions.pointer_action.move_to(canvas, 60, 40)
        actions.pointer_action.pointer_up()
        actions.perform()

    def _clear_canvas(self) -> None:
        """Xóa sạch nét vẽ trên canvas bằng nút CLEAR."""
        WebDriverWait(self.driver, DEFAULT_WAIT).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_CLEAR))
        ).click()

    def setUp(self) -> None:
        """Đảm bảo đang ở màn DRAWING trước mỗi ca kiểm thử."""
        self.assertIsNotNone(self.driver, "Appium driver chưa được khởi tạo.")
        WebDriverWait(self.driver, DEFAULT_WAIT).until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_DRAWING_SCREEN)
            )
        )

    def test_01_draw_stroke_with_action_builder_and_verify_canvas_changed(self) -> None:
        """TC01: Vẽ nét chữ Z bằng ActionBuilder/PointerInput và xác nhận thay đổi bằng element.screenshot()."""
        self._clear_canvas()
        canvas = self._get_canvas()

        # Chụp ảnh phần tử canvas trước khi vẽ (Hàm bắt buộc: screenshot trên WebElement)
        before_path = os.path.join(OUTPUT_DIR, "tc01_canvas_before.png")
        self.assertTrue(canvas.screenshot(before_path))
        before_png = canvas.screenshot_as_png

        # Vẽ chữ Z trực tiếp lên canvas bằng ActionBuilder + PointerInput (touch)
        self._draw_z_with_action_builder(canvas)

        # Chờ chủ động đến khi dữ liệu ảnh phần tử thay đổi (không dùng time.sleep)
        WebDriverWait(self.driver, 8).until(
            lambda d: self._get_canvas().screenshot_as_png != before_png
        )
        after_path = os.path.join(OUTPUT_DIR, "tc01_canvas_after.png")
        self.assertTrue(self._get_canvas().screenshot(after_path))
        self.assertNotEqual(
            before_png,
            self._get_canvas().screenshot_as_png,
            "Ảnh phần tử canvas không thay đổi sau thao tác vẽ ActionBuilder.",
        )

    def test_02_draw_with_mobile_drag_gesture_and_clear(self) -> None:
        """TC02: Vẽ nét bằng execute_script('mobile: dragGesture') và kiểm tra nút CLEAR."""
        self._clear_canvas()
        canvas = self._get_canvas()
        empty_png = canvas.screenshot_as_png

        # Tính tọa độ kéo nằm trong vùng vẽ signature-pad
        loc = canvas.location
        size = canvas.size
        start_x = int(loc["x"] + size["width"] * 0.2)
        start_y = int(loc["y"] + size["height"] * 0.25)
        end_x = int(loc["x"] + size["width"] * 0.8)
        end_y = int(loc["y"] + size["height"] * 0.6)

        # Thực hiện thao tác kéo vẽ bằng lệnh mobile: dragGesture
        self.driver.execute_script(
            "mobile: dragGesture",
            {
                "startX": start_x,
                "startY": start_y,
                "endX": end_x,
                "endY": end_y,
                "speed": 600,
            },
        )

        # Chờ canvas cập nhật nét vẽ rồi chụp ảnh phần tử trước khi xóa
        WebDriverWait(self.driver, 8).until(
            lambda d: self._get_canvas().screenshot_as_png != empty_png
        )
        drawn_png = self._get_canvas().screenshot_as_png
        self._get_canvas().screenshot(os.path.join(OUTPUT_DIR, "tc02_before_clear.png"))

        # Bấm nút CLEAR và chờ canvas trở lại trạng thái đã xóa
        self._clear_canvas()
        WebDriverWait(self.driver, 8).until(
            lambda d: self._get_canvas().screenshot_as_png != drawn_png
        )
        cleared_png = self._get_canvas().screenshot_as_png
        self._get_canvas().screenshot(os.path.join(OUTPUT_DIR, "tc02_after_clear.png"))
        self.assertNotEqual(
            drawn_png,
            cleared_png,
            "Canvas không thay đổi sau khi bấm nút CLEAR.",
        )

    def test_03_save_drawing_deny_permission_alert(self) -> None:
        """TC03 (Ca tiêu cực): Vẽ nét, bấm SAVE và từ chối quyền lưu trữ qua switch_to.alert.dismiss()."""
        self._clear_canvas()
        canvas = self._get_canvas()
        before_png = canvas.screenshot_as_png
        self._draw_z_with_action_builder(canvas)
        WebDriverWait(self.driver, 8).until(
            lambda d: self._get_canvas().screenshot_as_png != before_png
        )

        # Bấm SAVE để kích hoạt hộp thoại xin quyền bộ nhớ Android
        WebDriverWait(self.driver, DEFAULT_WAIT).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_SAVE))
        ).click()

        # Chờ hộp thoại quyền xuất hiện và bắt bằng driver.switch_to.alert
        WebDriverWait(self.driver, DEFAULT_WAIT).until(EC.alert_is_present())
        permission_alert = self.driver.switch_to.alert
        alert_text = permission_alert.text
        self.assertIn("Allow Swag Labs Mobile App", alert_text)
        self.driver.save_screenshot(os.path.join(OUTPUT_DIR, "tc03_permission_deny.png"))

        # Từ chối quyền (Deny)
        permission_alert.dismiss()

        # Swag Labs hiển thị hộp thoại thông báo yêu cầu cấp quyền để lưu bản vẽ
        WebDriverWait(self.driver, DEFAULT_WAIT).until(EC.alert_is_present())
        denied_notice = self.driver.switch_to.alert
        self.assertIn("Grant me permission to save the drawing", denied_notice.text)
        denied_notice.accept()

        # Xác nhận quay lại màn DRAWING an toàn sau khi đóng hộp thoại
        WebDriverWait(self.driver, DEFAULT_WAIT).until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_DRAWING_SCREEN)
            )
        )

    def test_04_save_drawing_allow_permission_and_confirm_saved_alert(self) -> None:
        """TC04: Vẽ nét, bấm SAVE, cấp quyền (accept) và xác nhận hộp thoại lưu thành công."""
        self._clear_canvas()
        canvas = self._get_canvas()
        before_png = canvas.screenshot_as_png
        self._draw_z_with_action_builder(canvas)
        WebDriverWait(self.driver, 8).until(
            lambda d: self._get_canvas().screenshot_as_png != before_png
        )

        # Bấm SAVE
        WebDriverWait(self.driver, DEFAULT_WAIT).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_SAVE))
        ).click()

        # Xử lý tuần tự chuỗi hộp thoại Android (Rationale nếu vừa từ chối ở TC03 -> Cấp quyền -> Lưu thành công)
        saved_text = ""
        for _ in range(4):
            WebDriverWait(self.driver, DEFAULT_WAIT).until(EC.alert_is_present())
            current_alert = self.driver.switch_to.alert
            alert_text = current_alert.text
            if "Drawing saved successfully to gallery" in alert_text:
                saved_text = alert_text
                self.driver.save_screenshot(
                    os.path.join(OUTPUT_DIR, "tc04_save_success_alert.png")
                )
                current_alert.accept()
                break
            # Đồng ý hộp thoại giải thích quyền (Rationale) hoặc hộp thoại xin quyền hệ thống
            current_alert.accept()

        self.assertIn("Save drawing", saved_text)
        self.assertIn("Drawing saved successfully to gallery", saved_text)

        # Xác nhận đã đóng hộp thoại và trở về màn DRAWING
        WebDriverWait(self.driver, DEFAULT_WAIT).until(
            EC.visibility_of_element_located(
                (AppiumBy.ACCESSIBILITY_ID, ACC_DRAWING_SCREEN)
            )
        )

    def test_05_save_empty_canvas_no_alert(self) -> None:
        """TC05 (Ca biên/tiêu cực): Bấm SAVE trên canvas trống không bật hộp thoại lưu."""
        self._clear_canvas()
        WebDriverWait(self.driver, DEFAULT_WAIT).until(
            EC.element_to_be_clickable((AppiumBy.ACCESSIBILITY_ID, ACC_SAVE))
        ).click()

        # Xác nhận không có hộp thoại nào bật lên và switch_to.alert ném NoAlertPresentException
        with self.assertRaises(TimeoutException):
            WebDriverWait(self.driver, SHORT_WAIT).until(EC.alert_is_present())
        with self.assertRaises(NoAlertPresentException):
            _ = self.driver.switch_to.alert

        self.driver.save_screenshot(
            os.path.join(OUTPUT_DIR, "tc05_save_empty_canvas.png")
        )


if __name__ == "__main__":
    unittest.main()
