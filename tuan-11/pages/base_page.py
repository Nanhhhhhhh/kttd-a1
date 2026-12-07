"""
Tuần 11 – Page Object Model (Mục 6.2 Page object classes & 6.3 Page elements)
Định nghĩa lớp nền BasePage và descriptor BasePageElement dùng chung cho mọi màn hình.
"""

import os
from typing import List, Optional, Tuple

from appium.webdriver.webdriver import WebDriver
from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

DEFAULT_TIMEOUT = 15
Locator = Tuple[str, str]


class BasePageElement:
    """
    Descriptor đại diện cho một ô nhập liệu trên trang theo đúng mục 6.3 (Page elements)
    của tài liệu selenium-python: hỗ trợ gán giá trị trực tiếp qua thuộc tính.
    """

    def __init__(self, locator: Locator, timeout: int = DEFAULT_TIMEOUT) -> None:
        self.locator = locator
        self.timeout = timeout

    def __set__(self, obj: "BasePage", value: str) -> None:
        driver = obj.driver
        element = WebDriverWait(driver, self.timeout).until(
            EC.visibility_of_element_located(self.locator)
        )
        element.clear()
        if value:
            element.send_keys(value)

    def __get__(self, obj: "BasePage", owner: type) -> str:
        driver = obj.driver
        element = WebDriverWait(driver, self.timeout).until(
            EC.visibility_of_element_located(self.locator)
        )
        return element.text


class BasePage:
    """Lớp cơ sở cho toàn bộ các lớp Page Object của Swag Labs."""

    def __init__(self, driver: WebDriver, timeout: int = DEFAULT_TIMEOUT) -> None:
        self.driver = driver
        self.timeout = timeout

    def wait(self, timeout: Optional[int] = None) -> WebDriverWait:
        """Tạo đối tượng WebDriverWait với thời gian chờ tường minh."""
        return WebDriverWait(self.driver, timeout if timeout is not None else self.timeout)

    def find_visible(self, locator: Locator, timeout: Optional[int] = None) -> WebElement:
        """Chờ phần tử hiển thị trên giao diện và trả về WebElement."""
        return self.wait(timeout).until(EC.visibility_of_element_located(locator))

    def find_clickable(
        self, locator: Locator, timeout: Optional[int] = None
    ) -> WebElement:
        """Chờ phần tử sẵn sàng bấm được và trả về WebElement."""
        return self.wait(timeout).until(EC.element_to_be_clickable(locator))

    def click(self, locator: Locator, timeout: Optional[int] = None) -> None:
        """Chờ phần tử có thể bấm được rồi thực hiện click."""
        self.find_clickable(locator, timeout).click()

    def find_all(self, locator: Locator) -> List[WebElement]:
        """Trả về toàn bộ danh sách phần tử khớp locator."""
        return self.driver.find_elements(*locator)

    def scroll_screen(self, direction: str = "down", percent: float = 0.85) -> bool:
        """Cuộn vùng giữa màn hình theo hướng chỉ định bằng mobile: scrollGesture."""
        size = self.driver.get_window_size()
        return bool(
            self.driver.execute_script(
                "mobile: scrollGesture",
                {
                    "left": int(size["width"] * 0.1),
                    "top": int(size["height"] * 0.25),
                    "width": int(size["width"] * 0.8),
                    "height": int(size["height"] * 0.55),
                    "direction": direction,
                    "percent": percent,
                },
            )
        )

    def rotate_and_wait(self, target_orientation: str) -> dict:
        """Đổi hướng xoay màn hình (PORTRAIT/LANDSCAPE) và chờ kích thước cửa sổ cập nhật."""
        self.driver.orientation = target_orientation
        if target_orientation == "LANDSCAPE":
            self.wait().until(
                lambda d: d.orientation == "LANDSCAPE"
                and d.get_window_size()["width"] > d.get_window_size()["height"]
            )
        else:
            self.wait().until(
                lambda d: d.orientation == "PORTRAIT"
                and d.get_window_size()["height"] > d.get_window_size()["width"]
            )
        return self.driver.get_window_size()

    def save_screenshot(self, output_dir: str, filename: str) -> str:
        """Lưu ảnh chụp màn hình vào thư mục đầu ra và trả về đường dẫn đầy đủ."""
        os.makedirs(output_dir, exist_ok=True)
        path = os.path.join(output_dir, filename)
        self.driver.save_screenshot(path)
        return path
