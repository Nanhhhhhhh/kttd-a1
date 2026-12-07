"""
Tuần 11 – Page Object Model (Mục 6.4 Locators)
Tập trung toàn bộ bộ định vị (Locators) cho ứng dụng Android Swag Labs.
Khi giao diện thay đổi chỉ cần cập nhật duy nhất tại tệp này.
"""

from appium.webdriver.common.appiumby import AppiumBy
from selenium.webdriver.common.by import By


class LoginLocators:
    """Bộ định vị cho màn hình Đăng nhập (Login)."""

    LOGIN_CONTAINER = (AppiumBy.ACCESSIBILITY_ID, "test-Login")
    USERNAME_INPUT = (AppiumBy.ACCESSIBILITY_ID, "test-Username")
    PASSWORD_INPUT = (AppiumBy.ACCESSIBILITY_ID, "test-Password")
    LOGIN_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-LOGIN")
    ERROR_MESSAGE_TEXT = (
        By.XPATH,
        "//android.view.ViewGroup[@content-desc='test-Error message']/android.widget.TextView",
    )


class ProductsLocators:
    """Bộ định vị cho màn hình danh sách sản phẩm (PRODUCTS)."""

    CONTAINER = (AppiumBy.ACCESSIBILITY_ID, "test-PRODUCTS")
    MENU_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Menu")
    CART_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Cart")
    CART_BADGE_TEXT = (
        By.XPATH,
        "//android.view.ViewGroup[@content-desc='test-Cart']//android.widget.TextView",
    )
    SORT_MODAL_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-Modal Selector Button")
    ITEM_TITLE = (AppiumBy.ACCESSIBILITY_ID, "test-Item title")
    ITEM_PRICE = (AppiumBy.ACCESSIBILITY_ID, "test-Price")
    ADD_TO_CART_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")
    REMOVE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-REMOVE")
    NON_EXISTENT = (AppiumBy.ACCESSIBILITY_ID, "test-NonExistentElement")

    @staticmethod
    def sort_option(label: str) -> tuple:
        """Trả về locator cho một tùy chọn sắp xếp theo nhãn hiển thị."""
        return (By.XPATH, f"//*[@text='{label}']")

    @staticmethod
    def scroll_to_product_text(product_name: str) -> tuple:
        """Trả về locator UiScrollable để cuộn đến sản phẩm có tên cụ thể."""
        expr = (
            'new UiScrollable(new UiSelector().scrollable(true))'
            f'.scrollIntoView(new UiSelector().text("{product_name}"))'
        )
        return (AppiumBy.ANDROID_UIAUTOMATOR, expr)


class ProductDetailLocators:
    """Bộ định vị cho màn hình Chi tiết sản phẩm (Inventory item page)."""

    BACK_TO_PRODUCTS = (AppiumBy.ACCESSIBILITY_ID, "test-BACK TO PRODUCTS")
    TITLE_TEXT = (
        By.XPATH,
        "//android.view.ViewGroup[@content-desc='test-Description']/android.widget.TextView[1]",
    )
    DESCRIPTION_TEXT = (
        By.XPATH,
        "//android.view.ViewGroup[@content-desc='test-Description']/android.widget.TextView[2]",
    )
    PRICE_TEXT = (AppiumBy.ACCESSIBILITY_ID, "test-Price")
    ADD_TO_CART_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-ADD TO CART")
    REMOVE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-REMOVE")

    @staticmethod
    def uiautomator_text(text_value: str) -> tuple:
        """Trả về locator ANDROID_UIAUTOMATOR khớp chính xác chuỗi văn bản."""
        return (AppiumBy.ANDROID_UIAUTOMATOR, f'new UiSelector().text("{text_value}")')


class MenuLocators:
    """Bộ định vị cho ngăn kéo Menu chính."""

    DRAWING_ITEM = (AppiumBy.ACCESSIBILITY_ID, "test-DRAWING")
    LOGOUT_ITEM = (AppiumBy.ACCESSIBILITY_ID, "test-LOGOUT")
    RESET_APP_ITEM = (AppiumBy.ACCESSIBILITY_ID, "test-RESET APP STATE")


class DrawingLocators:
    """Bộ định vị cho màn hình vẽ (DRAWING)."""

    SCREEN = (AppiumBy.ACCESSIBILITY_ID, "test-DRAWING-SCREEN")
    SIGNATURE_PAD = (By.XPATH, "//android.view.View[@resource-id='signature-pad']")
    CLEAR_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-CLEAR")
    SAVE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-SAVE")


class CartLocators:
    """Bộ định vị cho màn hình giỏ hàng (YOUR CART)."""

    HEADER = (By.XPATH, "//android.widget.TextView[@text='YOUR CART']")
    CONTENT = (AppiumBy.ACCESSIBILITY_ID, "test-Cart Content")
    ITEM = (AppiumBy.ACCESSIBILITY_ID, "test-Item")
    ITEM_TITLES = (
        By.XPATH,
        "//android.view.ViewGroup[@content-desc='test-Description']/android.widget.TextView[1]",
    )
    ITEM_PRICES = (
        By.XPATH,
        "//android.view.ViewGroup[@content-desc='test-Price']/android.widget.TextView[1]",
    )
    ITEM_AMOUNTS = (
        By.XPATH,
        "//android.view.ViewGroup[@content-desc='test-Amount']/android.widget.TextView[1]",
    )
    REMOVE_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-REMOVE")
    CONTINUE_SHOPPING_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-CONTINUE SHOPPING")
    CHECKOUT_BUTTON = (AppiumBy.ACCESSIBILITY_ID, "test-CHECKOUT")
    CHECKOUT_FIRST_NAME = (AppiumBy.ACCESSIBILITY_ID, "test-First Name")
    CHECKOUT_CANCEL = (AppiumBy.ACCESSIBILITY_ID, "test-CANCEL")
