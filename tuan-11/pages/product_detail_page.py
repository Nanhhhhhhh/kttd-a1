"""Page Object cho màn hình Chi tiết sản phẩm (ProductDetailPage)."""

from selenium.webdriver.remote.webelement import WebElement

from locators import ProductDetailLocators
from pages.base_page import BasePage


class ProductDetailPage(BasePage):
    """Đóng gói các thao tác đọc thông tin, cuộn, thêm/xóa giỏ hàng và quay lại."""

    def is_loaded(self) -> bool:
        """Chờ và xác nhận nút BACK TO PRODUCTS đang hiển thị."""
        return self.find_visible(ProductDetailLocators.BACK_TO_PRODUCTS).is_displayed()

    def get_back_button(self) -> WebElement:
        """Trả về phần tử nút BACK TO PRODUCTS."""
        return self.find_visible(ProductDetailLocators.BACK_TO_PRODUCTS)

    def get_title_element(self) -> WebElement:
        """Trả về phần tử tiêu đề sản phẩm trong màn Chi tiết."""
        return self.find_visible(ProductDetailLocators.TITLE_TEXT)

    def get_title_by_uiautomator(self, expected_name: str) -> str:
        """Tìm tiêu đề sản phẩm bằng ANDROID_UIAUTOMATOR và trả về chuỗi text."""
        el = self.find_visible(ProductDetailLocators.uiautomator_text(expected_name))
        return el.text.strip()

    def get_price_after_scroll(self) -> str:
        """Cuộn xuống bằng mobile: scrollGesture để đọc đơn giá sản phẩm."""
        self.scroll_screen(direction="down", percent=1.0)
        return self.find_visible(ProductDetailLocators.PRICE_TEXT).text.strip()

    def add_to_cart(self) -> None:
        """Bấm ADD TO CART trên màn Chi tiết và chờ nút chuyển thành REMOVE."""
        self.click(ProductDetailLocators.ADD_TO_CART_BUTTON)
        self.find_visible(ProductDetailLocators.REMOVE_BUTTON)

    def remove_from_cart(self) -> None:
        """Bấm REMOVE trên màn Chi tiết và chờ nút quay lại ADD TO CART."""
        self.click(ProductDetailLocators.REMOVE_BUTTON)
        self.find_visible(ProductDetailLocators.ADD_TO_CART_BUTTON)

    def back_to_products(self) -> None:
        """Quay về màn PRODUCTS bằng nút BACK TO PRODUCTS."""
        self.click(ProductDetailLocators.BACK_TO_PRODUCTS)

    def back_via_device_button(self) -> None:
        """Quay về màn PRODUCTS bằng lệnh driver.back()."""
        self.driver.back()
