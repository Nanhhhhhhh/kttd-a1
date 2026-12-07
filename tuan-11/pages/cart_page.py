"""Page Object cho màn hình giỏ hàng (CartPage – YOUR CART)."""

from typing import List, Optional

from locators import CartLocators, ProductsLocators
from pages.base_page import BasePage


class CartPage(BasePage):
    """Đóng gói các thao tác kiểm tra danh sách, xóa sản phẩm và điều hướng trong YOUR CART."""

    def is_loaded(self) -> bool:
        """Chờ tiêu đề YOUR CART và khung danh sách hiển thị."""
        self.find_visible(CartLocators.HEADER)
        return self.find_visible(CartLocators.CONTENT).is_displayed()

    def get_item_count(self) -> int:
        """Đếm số phần tử sản phẩm đang hiển thị trong giỏ."""
        return len(self.find_all(CartLocators.ITEM))

    def get_visible_titles(self) -> List[str]:
        """Đọc danh sách tên sản phẩm đang hiển thị trong giỏ hàng."""
        return [
            el.text.strip()
            for el in self.find_all(CartLocators.ITEM_TITLES)
            if el.text.strip()
        ]

    def get_visible_prices(self) -> List[str]:
        """Đọc danh sách đơn giá đang hiển thị trong giỏ hàng."""
        return [
            el.text.strip()
            for el in self.find_all(CartLocators.ITEM_PRICES)
            if el.text.strip()
        ]

    def get_cart_badge(self) -> Optional[str]:
        """Lấy chuỗi số hiển thị trên huy hiệu giỏ hàng."""
        badges = self.find_all(ProductsLocators.CART_BADGE_TEXT)
        return badges[0].text.strip() if badges else None

    def remove_first_item(self) -> None:
        """Bấm nút REMOVE của sản phẩm đầu tiên trong giỏ."""
        self.click(CartLocators.REMOVE_BUTTON)

    def _scroll_to_action(self, locator: tuple) -> None:
        """Cuộn trong khung YOUR CART tới khi nút hành động hiển thị."""
        for _ in range(4):
            found = self.find_all(locator)
            if found and found[0].is_displayed():
                return
            self.scroll_screen(direction="down", percent=0.9)

    def continue_shopping(self) -> None:
        """Cuộn tới nút CONTINUE SHOPPING và quay về màn PRODUCTS."""
        self._scroll_to_action(CartLocators.CONTINUE_SHOPPING_BUTTON)
        self.click(CartLocators.CONTINUE_SHOPPING_BUTTON)

    def proceed_to_checkout_and_cancel(self) -> bool:
        """Bấm CHECKOUT, kiểm tra màn CHECKOUT: INFORMATION hiển thị rồi bấm CANCEL."""
        self._scroll_to_action(CartLocators.CHECKOUT_BUTTON)
        self.click(CartLocators.CHECKOUT_BUTTON)
        visible = self.find_visible(CartLocators.CHECKOUT_FIRST_NAME).is_displayed()
        self.click(CartLocators.CHECKOUT_CANCEL)
        return visible
