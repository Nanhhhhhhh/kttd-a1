# KỊCH BẢN KIỂM THỬ TỰ ĐỘNG – TUẦN 10 (TEAM A1)

- **Học phần:** Kiểm thử phần mềm – Thực hành kiểm thử tự động (INT1401)
- **Nhóm thực hiện:** Nhóm A1 (App Testing Team 1 / N01)
- **Chức năng 5:** Xoay màn hình (`Portrait / Landscape`) trên Swag Labs Android – `PRODUCTS` & Chi tiết sản phẩm
- **Mục tài liệu Selenium-Python:** `7.19 Remote WebDriver`, `7.20 WebElement`, `8.7 Screenshot`

---

## 1. Danh sách 5 Test Cases chi tiết

| Mã TC | Tên ca kiểm thử | Loại | Các bước thực hiện | Dữ liệu đầu vào | Kết quả mong đợi |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **TC01** | Kiểm tra kích thước cửa sổ & hình học phần tử ở chiều dọc (`PORTRAIT`) | Tích cực | 1. Đăng nhập ở `PORTRAIT`, kiểm tra `driver.orientation == "PORTRAIT"` và `get_window_size()` (`320x640`)<br>2. Đọc `size` và `location` của `test-PRODUCTS`, nút lọc và tiêu đề sản phẩm đầu tiên<br>3. Xác nhận phần tử nằm gọn trong biên cửa sổ, lưu `tc01_products_portrait.png` | Chiều mặc định `PORTRAIT` | `width = 320 < height = 640`; `test-PRODUCTS` rộng toàn màn hình (`320px`); các phần tử hợp lệ |
| **TC02** | Hiển thị màn `PRODUCTS` ở chiều ngang (`LANDSCAPE`) & so sánh `size` / `location` | Tích cực | 1. Bật `wm set-fix-to-user-rotation enabled`, xoay sang `LANDSCAPE` (`640x320`)<br>2. Đăng nhập ở `LANDSCAPE` vào màn `PRODUCTS`<br>3. Xác nhận `get_window_size()` hoán đổi `width ↔ height`, `test-PRODUCTS` dịch vào khung letterbox (`x > 0`, `width < 320`), lưu `tc02_products_landscape.png` | Chiều ngang `LANDSCAPE` (`640x320`) | Cửa sổ hoán đổi thành `640x320`; `PRODUCTS` hiển thị trong khung tương thích letterbox (`x=240`, `width=160`) |
| **TC03** | Kiểm thử màn Chi tiết sản phẩm trên cả hai chiều `LANDSCAPE` và `PORTRAIT` | Tích cực | 1. Ở `LANDSCAPE`, cuộn và mở chi tiết `Sauce Labs Backpack`, đo `size`/`location` nút `test-BACK TO PRODUCTS`, lưu `tc03_detail_landscape.png`<br>2. Xoay về `PORTRAIT`, đăng nhập và mở lại chi tiết `Sauce Labs Backpack`, đo lại `size`/`location` nút `test-BACK TO PRODUCTS`, lưu `tc03_detail_portrait.png` | Màn Chi tiết `Sauce Labs Backpack` | Ở `LANDSCAPE` nút `BACK TO PRODUCTS` thu hẹp (`140px`, `x=250`); ở `PORTRAIT` mở rộng toàn chiều ngang (`300px`, `x=10`) |
| **TC04** | Xoay màn hình giữa phiên làm việc gây khởi tạo lại Activity (phát hiện lỗi thực tế) | Phát hiện lỗi | 1. Đăng nhập vào `PRODUCTS` ở chiều `PORTRAIT` (`320x640`)<br>2. Xoay đột ngột `driver.orientation = "LANDSCAPE"` giữa phiên<br>3. Kiểm tra màn hình hiện tại: `MainActivity` bị Android tạo lại khiến ứng dụng mất phiên và quay về `test-Login` (ô `test-Username` co từ `240px` xuống `80px`), lưu `tc04_rotation_resets_to_login.png` | Xoay giữa phiên `PORTRAIT → LANDSCAPE` | Xác nhận & ghi nhận lỗi thực tế của Swag Labs v2.7.1: mất phiên về màn đăng nhập và cắt chữ ô nhập liệu |
| **TC05** | Kiểm chứng khóa hướng dọc mặc định trong `AndroidManifest.xml` (`InvalidElementStateException`) | Tiêu cực / Ràng buộc | 1. Tắt `wm set-fix-to-user-rotation disabled` (tôn trọng cấu hình gốc APK)<br>2. Gọi `driver.orientation = "LANDSCAPE"`<br>3. Xác nhận Appium ném `InvalidElementStateException` và `driver.orientation` giữ `"PORTRAIT"`, lưu `tc05_rotation_locked_portrait.png` | `fix-to-user-rotation = disabled` | Ném đúng `InvalidElementStateException` do `MainActivity` khóa `SCREEN_ORIENTATION_PORTRAIT` |

---

## 2. Đối chiếu 6 Hàm / Lớp bắt buộc của Tuần 10 (Team A1)

| Hàm / Lớp bắt buộc | Vị trí áp dụng | Vai trò kỹ thuật |
| :--- | :--- | :--- |
| `orientation` | `self.driver.orientation = "LANDSCAPE"` / `"PORTRAIT"` | Đọc và thay đổi hướng màn hình thiết bị Android qua W3C WebDriver |
| `get_window_size` | `size = self.driver.get_window_size()` | Lấy `width`, `height` khung nhìn để xác thực hoán đổi kích thước khi xoay |
| `size` | `element.size` (`width`, `height`) | Đo kích thước thực tế của `PRODUCTS`, `BACK TO PRODUCTS` và `Username` ở 2 chiều |
| `location` | `element.location` (`x`, `y`) | Đo tọa độ dịch chuyển của phần tử khi Android kích hoạt chế độ letterbox ngang |
| `save_screenshot` | `self.driver.save_screenshot(...)` | Lưu ảnh minh chứng trực quan cả `PORTRAIT` và `LANDSCAPE` (Mục 8.7) |
| `WebDriverWait` | `WebDriverWait(self.driver, 15).until(...)` | Chờ hướng xoay, kích thước cửa sổ và giao diện sau khi xoay ổn định, không dùng `time.sleep` |
