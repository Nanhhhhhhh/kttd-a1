# Ghi chú Tuần 10 – Nhóm A1 (Xoay màn hình Portrait / Landscape)

## 1. Kết quả thực thi kiểm thử Tuần 10
- **Bộ kiểm thử (`tuan-10/test_xoay_man_hinh.py`):** **5 / 5 PASSED** trong **50.74s** trên máy ảo Android `Pixel_API_30` + Appium 3.9.0.
- Toàn bộ 5 ca chạy thật, sử dụng đầy đủ 6 API bắt buộc (`orientation`, `get_window_size`, `size`, `location`, `save_screenshot`, `WebDriverWait`), không dùng `time.sleep` hay mock.

## 2. Phát hiện lỗi & ràng buộc thực tế trên Swag Labs Android v2.7.1
1. **Khóa hướng dọc trong `AndroidManifest.xml` (TC05):** `MainActivity` của Swag Labs v2.7.1 thiết lập `mCurrentAppOrientation=SCREEN_ORIENTATION_PORTRAIT`. Khi tôn trọng cấu hình gốc (`wm set-fix-to-user-rotation disabled`), lệnh `driver.orientation = "LANDSCAPE"` ném đúng `InvalidElementStateException`.
2. **Lỗi mất phiên đăng nhập khi xoay giữa phiên (TC04 – Real Defect):** Khi bật chế độ ép xoay hệ thống (`wm set-fix-to-user-rotation enabled`) và xoay từ `PORTRAIT` sang `LANDSCAPE` ngay trên màn `PRODUCTS`, Android khởi tạo lại (`recreate`) `MainActivity` khiến trạng thái React Native Navigation bị xóa và người dùng bị đẩy về màn `test-Login`.
3. **Lỗi hiển thị Letterbox & cắt chữ (TC02, TC03, TC04):** Ở chế độ ngang `640x320`, Android ép Swag Labs vào khung letterbox ở giữa màn hình (`x=240`, rộng `160px`), làm ô nhập liệu `test-Username` co từ `240px` xuống `80px` và cắt chữ `"Username"` → `"Usernam"`, nút `BACK TO PRODUCTS` co từ `300px` xuống `140px`.

## 3. Đóng góp của từng thành viên
- **Nguyễn Bá Tùng Bách (A45575):** Thiết kế 5 ca kiểm thử trong `tuan-10/testcases.md`, bao phủ cả kiểm thử hình học, đối chiếu 2 chiều xoay trên Chi tiết sản phẩm và ca ràng buộc Manifest.
- **Đoàn Ngọc Huy (A46445):** Cài đặt TC01 & TC02 kiểm chứng `orientation`, `get_window_size`, `element.size`, `element.location` ở cả `PORTRAIT` (`320x640`) và `LANDSCAPE` (`640x320`).
- **Đặng Hoàng Nam (A45514):** Cài đặt TC03 (đối chiếu nút `BACK TO PRODUCTS` ở 2 chiều xoay), TC04 (phát hiện lỗi mất phiên khi xoay giữa chừng) và TC05 (`InvalidElementStateException`).
- **Phạm Hùng (A43714):** Chạy kiểm thử thực nghiệm, chụp đầy đủ 6 ảnh minh chứng (`PORTRAIT` & `LANDSCAPE`), xuất `tuan-10/anh/report.html` và tổng hợp `notes.md`.
- **Đoàn Nam Anh (A46489 – Nhóm trưởng):** Quản lý nhánh `week-10`, review 4 PR nhánh con, kiểm tra cơ chế `tearDownClass` luôn khôi phục `PORTRAIT` + `set-fix-to-user-rotation disabled`, và gộp vào `main`.

## 4. Ghi chú sử dụng AI
- **Đã hỏi AI:** Nguyên nhân Appium báo `Screen rotation cannot be changed to ROTATION_270 after 2000ms. Is it locked programmatically?` trên Android 11 và cách kiểm tra `mCurrentAppOrientation` qua `adb shell dumpsys window displays`.
- **Kiểm chứng:** Đã tự kiểm tra `dumpsys window displays`, bật/tắt `wm set-fix-to-user-rotation` và ghi nhận đầy đủ bằng ảnh chụp thật trong `tuan-10/anh/`.
