"""Page Object cho màn hình danh sách sản phẩm (ProductsPage)."""

from typing import List, Optional

from selenium.webdriver.remote.webelement import WebElement
from selenium.webdriver.support import expected_conditions as EC

from locators import MenuLocators, ProductsLocators
from pages.base_page import BasePage


class ProductsPage(BasePage):
    """Đóng gói các thao tác sắp xếp, mở chi tiết, thêm giỏ hàng và mở menu trên PRODUCTS."""

    def is_loaded(self) -> bool:
        """Chờ và xác nhận màn hình PRODUCTS đang hiển thị."""
        return self.find_visible(ProductsLocators.CONTAINER).is_displayed()

    def select_sort_option(self, option_text: str) -> None:
        """Mở bộ lọc sắp xếp, chọn tiêu chí và chờ hộp thoại đóng hoàn toàn."""
        self.click(ProductsLocators.SORT_MODAL_BUTTON)
        option_locator = ProductsLocators.sort_option(option_text)
        self.click(option_locator)
        self.wait().until(EC.invisibility_of_element_located(option_locator))
        self.find_visible(ProductsLocators.ITEM_TITLE)

    def get_visible_titles(self) -> List[str]:
        """Lấy danh sách tên sản phẩm đang hiển thị."""
        return [
            el.text.strip()
            for el in self.find_all(ProductsLocators.ITEM_TITLE)
            if el.text.strip()
        ]

    def get_visible_prices(self) -> List[float]:
        """Lấy danh sách giá sản phẩm đang hiển thị dưới dạng số thực."""
        return [
            float(el.text.replace("$", "").strip())
            for el in self.find_all(ProductsLocators.ITEM_PRICE)
            if el.text.strip()
        ]

    def open_first_product(self) -> tuple:
        """Đọc tên, giá sản phẩm đầu tiên (nếu đang trong viewport) và bấm mở màn Chi tiết."""
        first_title = self.find_clickable(ProductsLocators.ITEM_TITLE)
        name = first_title.text.strip()
        prices = self.find_all(ProductsLocators.ITEM_PRICE)
        price = prices[0].text.strip() if prices else ""
        first_title.click()
        return name, price

    def scroll_and_open_product(self, product_name: str) -> None:
        """Cuộn tìm sản phẩm theo tên bằng UiScrollable và bấm mở chi tiết."""
        locator = ProductsLocators.scroll_to_product_text(product_name)
        self.click(locator)

    def add_first_available_to_cart(self) -> None:
        """Bấm nút ADD TO CART đầu tiên đang khả dụng trên màn PRODUCTS."""
        buttons = self.find_all(ProductsLocators.ADD_TO_CART_BUTTON)
        if not buttons:
            raise AssertionError("Không tìm thấy nút ADD TO CART trên màn PRODUCTS.")
        buttons[0].click()

    def get_cart_badge(self) -> Optional[str]:
        """Trả về chuỗi số hiển thị trên biểu tượng giỏ hàng, hoặc None nếu trống."""
        badges = self.find_all(ProductsLocators.CART_BADGE_TEXT)
        return badges[0].text.strip() if badges else None

    def open_cart(self) -> None:
        """Mở màn hình giỏ hàng YOUR CART."""
        self.click(ProductsLocators.CART_BUTTON)

    def open_drawing_via_menu(self) -> None:
        """Mở ngăn kéo Menu và chọn màn hình DRAWING."""
        self.click(ProductsLocators.MENU_BUTTON)
        self.click(MenuLocators.DRAWING_ITEM)

    def get_container(self) -> WebElement:
        """Trả về phần tử khung danh sách PRODUCTS để kiểm tra kích thước/tọa độ."""
        return self.find_visible(ProductsLocators.CONTAINER)
