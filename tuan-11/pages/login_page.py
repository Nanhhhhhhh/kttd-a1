"""Page Object cho màn hình Đăng nhập (LoginPage) của Swag Labs Android."""

from locators import LoginLocators
from pages.base_page import BasePage, BasePageElement


class LoginPage(BasePage):
    """Đóng gói toàn bộ thao tác nhập liệu và kiểm tra lỗi trên màn Đăng nhập."""

    username_input = BasePageElement(LoginLocators.USERNAME_INPUT)
    password_input = BasePageElement(LoginLocators.PASSWORD_INPUT)

    def is_loaded(self) -> bool:
        """Kiểm tra màn hình đăng nhập đã hiển thị."""
        return self.find_visible(LoginLocators.USERNAME_INPUT).is_displayed()

    def _scroll_to_login_button_if_needed(self) -> None:
        """Cuộn xuống nút LOGIN khi màn hình ở chế độ LANDSCAPE có chiều cao hẹp."""
        if self.find_all(LoginLocators.LOGIN_BUTTON):
            return
        container = self.find_visible(LoginLocators.LOGIN_CONTAINER)
        loc = container.location
        size = container.size
        self.driver.execute_script(
            "mobile: scrollGesture",
            {
                "left": loc["x"] + 10,
                "top": loc["y"] + 40,
                "width": max(size["width"] - 20, 40),
                "height": max(size["height"] - 80, 80),
                "direction": "down",
                "percent": 1.0,
            },
        )

    def login(self, username: str, password: str) -> None:
        """Nhập thông tin tài khoản qua PageElement descriptor và bấm nút LOGIN."""
        self.username_input = username
        self.password_input = password
        self._scroll_to_login_button_if_needed()
        self.click(LoginLocators.LOGIN_BUTTON)

    def get_error_message(self) -> str:
        """Lấy nội dung thông báo lỗi đăng nhập khi thông tin không hợp lệ."""
        return self.find_visible(LoginLocators.ERROR_MESSAGE_TEXT).text.strip()
