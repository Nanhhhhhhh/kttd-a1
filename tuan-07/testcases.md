# KỊCH BẢN KIỂM THỬ TỰ ĐỘNG – TUẦN 07 (TEAM A1)

- **Học phần:** Kiểm thử phần mềm – Thực hành kiểm thử tự động (INT1401)
- **Nhóm thực hiện:** Nhóm A1 (App Testing Team 1 / N01)
- **Chức năng 2:** Chi tiết sản phẩm & quay lại (Product Detail & Navigation)
- **Màn hình kiểm thử:** Swag Labs (Android) – `PRODUCTS` ↔ `Inventory item page`
- **Mục tài liệu Selenium-Python:** `3.6 History and location`, `5.1 Explicit Waits`, `7.19 Remote WebDriver`, `7.1 Exceptions`

---

## 1. Danh sách 5 Test Cases chi tiết

| Mã TC | Tên ca kiểm thử | Loại | Các bước thực hiện | Dữ liệu đầu vào | Kết quả mong đợi |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **TC01** | Mở chi tiết sản phẩm & đối chiếu tên, giá | Tích cực | 1. Đọc tên & giá sản phẩm đầu tiên trên `PRODUCTS`<br>2. Bấm (`click`) vào tiêu đề sản phẩm<br>3. Chờ màn chi tiết bằng `WebDriverWait`, tìm tiêu đề bằng `AppiumBy.ANDROID_UIAUTOMATOR`<br>4. Cuộn xuống bằng `mobile: scrollGesture` để đọc `test-Price` | `Sauce Labs Backpack` (`$29.99`) | Tên và giá ở màn chi tiết khớp 100% với màn danh sách; mô tả sản phẩm không rỗng |
| **TC02** | Cuộn tìm sản phẩm phía dưới, mở chi tiết & thêm vào giỏ | Tích cực | 1. Dùng `UiScrollable` (`ANDROID_UIAUTOMATOR`) cuộn tới `Sauce Labs Onesie`<br>2. Bấm mở chi tiết sản phẩm<br>3. Cuộn bằng `mobile: scrollGesture` tới `test-ADD TO CART` và bấm thêm<br>4. Kiểm tra nút đổi thành `test-REMOVE` và giỏ hàng hiển thị `1`, rồi bấm `test-REMOVE` dọn trạng thái | `Sauce Labs Onesie` (`$7.99`) | Thêm vào giỏ hàng từ màn chi tiết thành công, huy hiệu giỏ hàng tăng lên `1` |
| **TC03** | Quay lại màn `PRODUCTS` bằng nút UI và `driver.back()` | Tích cực | 1. Mở chi tiết `Sauce Labs Backpack`<br>2. Bấm `test-BACK TO PRODUCTS` → xác nhận quay lại `PRODUCTS`<br>3. Mở lại chi tiết sản phẩm<br>4. Gọi `driver.back()` (nút Back hệ thống Android) → xác nhận quay lại `PRODUCTS` | Nút `test-BACK TO PRODUCTS` & `driver.back()` | Cả hai cách điều hướng đều đưa người dùng về màn `PRODUCTS` ổn định |
| **TC04** | Bắt ngoại lệ `StaleElementReferenceException` sau khi hủy màn Chi tiết | Ngoại lệ | 1. Mở màn Chi tiết sản phẩm và giữ tham chiếu `detail_title` & `test-BACK TO PRODUCTS`<br>2. Gọi `driver.back()` quay về `PRODUCTS` (React Navigation hủy màn Chi tiết)<br>3. Truy cập lại `detail_title.text` & `back_btn.is_displayed()`<br>4. Truy vấn lại (`re-locate`) phần tử mới trên `PRODUCTS` bằng `WebDriverWait` | Tham chiếu phần tử màn Chi tiết đã bị unmount | Ném đúng `StaleElementReferenceException`; truy vấn lại trên `PRODUCTS` thành công |
| **TC05** | Tìm sản phẩm không tồn tại bằng `ANDROID_UIAUTOMATOR` | Tiêu cực | 1. Ở màn `PRODUCTS`, dùng `WebDriverWait(driver, 2)` tìm phần tử có text không tồn tại qua `AppiumBy.ANDROID_UIAUTOMATOR` | `San Pham Khong Ton Tai 999` (timeout 2s) | Ném đúng `TimeoutException`, không làm gián đoạn bộ kiểm thử |

---

## 2. Đối chiếu 7 Hàm / Lớp bắt buộc của Tuần 7 (Team A1)

| Hàm / Lớp bắt buộc | Vị trí áp dụng | Vai trò kỹ thuật |
| :--- | :--- | :--- |
| `click` | `item_title.click()`, `add_btn.click()`, `back_btn.click()` | Tương tác mở chi tiết, thêm giỏ hàng, quay lại danh sách |
| `text` | `title_el.text`, `price_el.text`, `cart_badge.text` | Trích xuất dữ liệu hiển thị để đối chiếu giữa hai màn hình |
| `back` | `self.driver.back()` trong TC03 | Kiểm thử điều hướng quay lại theo lịch sử hoạt động (Mục 3.6) |
| `WebDriverWait` | `WebDriverWait(self.driver, 15).until(...)` | Đồng bộ hóa chuyển màn hình, không dùng `time.sleep` (Mục 5.1) |
| `mobile: scrollGesture` | `self.driver.execute_script("mobile: scrollGesture", {...})` | Cuộn xuống phần giá và nút `ADD TO CART` trong màn chi tiết |
| `AppiumBy.ANDROID_UIAUTOMATOR` | `UiSelector().text(...)` & `UiScrollable(...)` | Tìm kiếm theo thuộc tính Android native và cuộn danh sách dài |
| `StaleElementReferenceException` | `with self.assertRaises(StaleElementReferenceException):` | Kiểm chứng ngoại lệ phần tử cũ sau khi đổi màn hình (Mục 7.1) |
