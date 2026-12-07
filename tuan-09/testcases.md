# KỊCH BẢN KIỂM THỬ TỰ ĐỘNG – TUẦN 09 (TEAM A1)

- **Học phần:** Kiểm thử phần mềm – Thực hành kiểm thử tự động (INT1401)
- **Nhóm thực hiện:** Nhóm A1 (App Testing Team 1 / N01)
- **Chức năng 4:** Màn giỏ hàng (`YOUR CART`) trên Swag Labs Android
- **Mục tài liệu Selenium-Python:** `5.1 Explicit Waits`, `7.20 WebElement`, `4.3 By XPath`

---

## 1. Danh sách 5 Test Cases chi tiết

| Mã TC | Tên ca kiểm thử | Loại | Các bước thực hiện | Dữ liệu đầu vào | Kết quả mong đợi |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **TC01** | Kiểm tra trạng thái giỏ hàng trống ban đầu | Biên | 1. Đăng nhập vào `PRODUCTS` và bấm ngay biểu tượng `test-Cart`<br>2. Chờ tiêu đề `YOUR CART` bằng `WebDriverWait` + `EC.visibility_of_element_located`<br>3. Gọi `find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item")` và kiểm tra huy hiệu giỏ hàng | Giỏ chưa có sản phẩm | Tiêu đề `YOUR CART` hiển thị; danh sách `test-Item` rỗng (`len == 0`); không có số huy hiệu |
| **TC02** | Thêm 2 sản phẩm từ `PRODUCTS` & kiểm tra tên, số lượng, giá trong `YOUR CART` | Tích cực | 1. Bấm `test-ADD TO CART` cho 2 sản phẩm đầu tiên (`Sauce Labs Backpack`, `Sauce Labs Bike Light`)<br>2. Xác nhận huy hiệu giỏ hàng = `"2"`, mở `test-Cart`<br>3. Đọc tên, số lượng (`1`) và giá (`$29.99`, `$9.99`) bằng `By.XPATH` + `find_elements` (cuộn giỏ để xác nhận món 2) | 2 sản phẩm đầu tiên | Huy hiệu giỏ = `"2"`; cả 2 sản phẩm có tên, số lượng `1` và giá khớp hoàn toàn |
| **TC03** | Xóa 1 sản phẩm trong `YOUR CART` & xác nhận cập nhật huy hiệu | Tích cực | 1. Cuộn lên đầu `YOUR CART`, bấm `test-REMOVE` của sản phẩm đầu tiên (`Sauce Labs Backpack`)<br>2. Chờ tên `Sauce Labs Backpack` biến mất khỏi giỏ<br>3. Xác nhận chỉ còn `Sauce Labs Bike Light` (`$9.99`) và huy hiệu giỏ giảm xuống `"1"` | Xóa `Sauce Labs Backpack` | Còn 1 sản phẩm duy nhất (`Sauce Labs Bike Light`); huy hiệu giỏ giảm từ `"2"` → `"1"` |
| **TC04** | `CONTINUE SHOPPING` giữ nguyên trạng thái giỏ & chuyển sang `CHECKOUT` | Tích cực | 1. Bấm `test-CONTINUE SHOPPING` → xác nhận về `PRODUCTS` và huy hiệu vẫn là `"1"`<br>2. Mở lại `test-Cart`, cuộn tới `test-CHECKOUT` và bấm `click()`<br>3. Xác nhận màn `CHECKOUT: INFORMATION` (`test-First Name`) xuất hiện rồi bấm `test-CANCEL` quay về | 1 sản phẩm trong giỏ | Trạng thái giỏ được bảo toàn khi quay lại mua tiếp; nút `CHECKOUT` điều hướng đúng |
| **TC05** | Xóa sản phẩm cuối cùng về giỏ hàng rỗng | Biên / Tiêu cực | 1. Mở `test-Cart`, bấm `test-REMOVE` xóa sản phẩm cuối cùng<br>2. Xác nhận `find_elements("test-Item")` = `0`, `find_elements("test-REMOVE")` = `0`<br>3. Xác nhận không còn huy hiệu số lượng trên biểu tượng `test-Cart` | Xóa món cuối (`Sauce Labs Bike Light`) | Giỏ hàng trở về rỗng sạch hoàn toàn, không còn nút `REMOVE` hay huy hiệu số |

---

## 2. Đối chiếu 6 Hàm / Lớp bắt buộc của Tuần 9 (Team A1)

| Hàm / Lớp bắt buộc | Vị trí áp dụng | Vai trò kỹ thuật |
| :--- | :--- | :--- |
| `AppiumBy.ACCESSIBILITY_ID` | `test-Cart`, `test-Item`, `test-REMOVE`, `test-CONTINUE SHOPPING`, `test-CHECKOUT` | Định vị ổn định các thành phần chính của màn giỏ hàng |
| `find_elements` | `driver.find_elements(AppiumBy.ACCESSIBILITY_ID, "test-Item")` & XPath | Đếm số lượng mục, đọc danh sách tên/giá và xác nhận trạng thái rỗng (`len == 0`) |
| `text` | `title_el.text`, `price_el.text`, `amount_el.text`, `badge_el.text` | Xác thực tên sản phẩm, đơn giá, số lượng `QTY` và số đếm trên huy hiệu giỏ |
| `click` | `add_btn.click()`, `remove_btn.click()`, `checkout_btn.click()` | Thao tác thêm, xóa sản phẩm và chuyển màn hình |
| `WebDriverWait` | `WebDriverWait(self.driver, 15).until(...)` | Đồng bộ hóa chuyển màn và cập nhật danh sách sau khi xóa |
| `EC.visibility_of_element_located` | `wait.until(EC.visibility_of_element_located((By.XPATH, ...)))` | Chờ tiêu đề `YOUR CART`, các mục sản phẩm và ô nhập `CHECKOUT` hiển thị |
