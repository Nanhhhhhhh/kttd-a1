"""Page Object cho màn hình vẽ & hộp thoại quyền (DrawingPage)."""

from selenium.webdriver.common.actions import interaction
from selenium.webdriver.common.actions.action_builder import ActionBuilder
from selenium.webdriver.common.actions.pointer_input import PointerInput
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC

from locators import DrawingLocators
from pages.base_page import BasePage


class DrawingPage(BasePage):
    """Đóng gói thao tác vẽ W3C Actions, dragGesture, xóa canvas và xử lý hộp thoại quyền."""

    def is_loaded(self) -> bool:
        """Chờ màn DRAWING và phần tử signature-pad hiển thị."""
        self.find_visible(DrawingLocators.SCREEN)
        return self.find_visible(DrawingLocators.SIGNATURE_PAD).is_displayed()

    def get_canvas(self) -> WebElement:
        """Trả về phần tử vùng vẽ signature-pad."""
        return self.find_visible(DrawingLocators.SIGNATURE_PAD)

    def clear_canvas(self) -> None:
        """Bấm nút CLEAR để xóa nét vẽ hiện tại."""
        self.click(DrawingLocators.CLEAR_BUTTON)

    def draw_z_with_action_builder(self) -> bytes:
        """Vẽ chữ Z bằng ActionBuilder + PointerInput(touch) và chờ ảnh phần tử thay đổi."""
        canvas = self.get_canvas()
        before_png = canvas.screenshot_as_png

        touch_input = PointerInput(interaction.POINTER_TOUCH, "finger")
        actions = ActionBuilder(self.driver, mouse=touch_input)
        actions.pointer_action.move_to(canvas, -60, -60)
        actions.pointer_action.pointer_down()
        actions.pointer_action.move_to(canvas, 60, -60)
        actions.pointer_action.move_to(canvas, -60, 40)
        actions.pointer_action.move_to(canvas, 60, 40)
        actions.pointer_action.pointer_up()
        actions.perform()

        self.wait(8).until(lambda d: self.get_canvas().screenshot_as_png != before_png)
        return self.get_canvas().screenshot_as_png

    def draw_with_drag_gesture(self) -> bytes:
        """Vẽ đường chéo bằng execute_script('mobile: dragGesture') và chờ canvas cập nhật."""
        canvas = self.get_canvas()
        before_png = canvas.screenshot_as_png
        loc = canvas.location
        size = canvas.size

        self.driver.execute_script(
            "mobile: dragGesture",
            {
                "startX": int(loc["x"] + size["width"] * 0.2),
                "startY": int(loc["y"] + size["height"] * 0.25),
                "endX": int(loc["x"] + size["width"] * 0.8),
                "endY": int(loc["y"] + size["height"] * 0.6),
                "speed": 600,
            },
        )
        self.wait(8).until(lambda d: self.get_canvas().screenshot_as_png != before_png)
        return self.get_canvas().screenshot_as_png

    def save_and_confirm_alerts(self) -> str:
        """Bấm SAVE, xử lý chuỗi hộp thoại quyền Android và trả về nội dung thông báo lưu thành công."""
        self.click(DrawingLocators.SAVE_BUTTON)
        for _ in range(4):
            self.wait().until(EC.alert_is_present())
            alert = self.driver.switch_to.alert
            text = alert.text
            alert.accept()
            if "Drawing saved successfully to gallery" in text:
                return text
        raise AssertionError("Không nhận được hộp thoại lưu bản vẽ thành công.")
