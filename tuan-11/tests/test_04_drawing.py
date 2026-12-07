"""Bộ kiểm thử Chức năng 3 – Màn DRAWING & hộp thoại quyền (DrawingPage – Tuần 8 tái cấu trúc POM)."""

import os

import pytest
from selenium.common.exceptions import NoAlertPresentException, TimeoutException
from selenium.webdriver.support import expected_conditions as EC

from conftest import OUTPUT_DIR
from locators import DrawingLocators
from pages import DrawingPage, ProductsPage


def test_draw_with_action_builder_and_verify_element_screenshot(logged_in_driver) -> None:
    """Mở Menu -> DRAWING, vẽ chữ Z bằng ActionBuilder + PointerInput và kiểm tra element.screenshot()."""
    products_page = ProductsPage(logged_in_driver)
    drawing_page = DrawingPage(logged_in_driver)

    products_page.open_drawing_via_menu()
    assert drawing_page.is_loaded()

    drawing_page.clear_canvas()
    before_png = drawing_page.get_canvas().screenshot_as_png
    after_png = drawing_page.draw_z_with_action_builder()
    assert after_png != before_png
    assert drawing_page.get_canvas().screenshot(
        os.path.join(OUTPUT_DIR, "pom_04_drawing_z.png")
    )


def test_draw_with_drag_gesture_and_clear_canvas(logged_in_driver) -> None:
    """Vẽ bằng mobile: dragGesture và kiểm tra nút CLEAR xóa sạch nét vẽ."""
    drawing_page = DrawingPage(logged_in_driver)
    drawing_page.clear_canvas()
    drawn_png = drawing_page.draw_with_drag_gesture()

    drawing_page.clear_canvas()
    drawing_page.wait(8).until(
        lambda d: drawing_page.get_canvas().screenshot_as_png != drawn_png
    )
    assert drawing_page.get_canvas().screenshot_as_png != drawn_png


def test_save_drawing_alerts_and_empty_canvas_no_alert(logged_in_driver) -> None:
    """Cấp quyền lưu trữ qua switch_to.alert khi có nét vẽ, và xác nhận canvas trống không bật alert."""
    drawing_page = DrawingPage(logged_in_driver)
    drawing_page.clear_canvas()
    drawing_page.draw_z_with_action_builder()

    saved_msg = drawing_page.save_and_confirm_alerts()
    assert "Drawing saved successfully to gallery" in saved_msg
    drawing_page.save_screenshot(OUTPUT_DIR, "pom_04_drawing_saved.png")

    # Ca biên: xóa trắng canvas rồi bấm SAVE không bật alert nào
    drawing_page.clear_canvas()
    drawing_page.click(DrawingLocators.SAVE_BUTTON)
    with pytest.raises(TimeoutException):
        drawing_page.wait(2).until(EC.alert_is_present())
    with pytest.raises(NoAlertPresentException):
        _ = logged_in_driver.switch_to.alert
