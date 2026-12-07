# Ghi chú Tuần 7 – Nhóm A1 (Chờ đúng lúc & Chi tiết sản phẩm / Quay lại)

## 1. Thí nghiệm có và không có lệnh chờ (Wait Experiment)
- **Không dùng lệnh chờ:** Ngay sau khi bấm `test-LOGIN` hoặc bấm vào tiêu đề sản phẩm trên `PRODUCTS`, nếu gọi ngay `find_element(AppiumBy.ACCESSIBILITY_ID, "test-BACK TO PRODUCTS")` sẽ gặp `NoSuchElementException` do giao diện React Native đang trong quá trình render chuyển màn hình.
- **Thêm lệnh chờ tường minh (`WebDriverWait` + `EC.visibility_of_element_located` / `EC.element_to_be_clickable`):** Toàn bộ 5/5 ca kiểm thử chạy ổn định (51.25s trên máy ảo `Pixel_API_30`), không cần bất kỳ lệnh `time.sleep` nào.

## 2. Phát hiện kỹ thuật thực tế về `StaleElementReferenceException`
- Khi đi **tới** (`PRODUCTS` → Chi tiết sản phẩm), React Navigation vẫn giữ màn `PRODUCTS` trong ngăn xếp điều hướng (stack), nên tham chiếu phần tử từ màn `PRODUCTS` chưa bị hủy ngay.
- Khi đi **lui** (`driver.back()` từ Chi tiết → `PRODUCTS`), màn Chi tiết bị **unmount** hoàn toàn; lúc này truy cập `.text` hay `.is_displayed()` trên phần tử màn Chi tiết lập tức ném `StaleElementReferenceException`. Đây là lý do quy tắc vàng trong kiểm thử Mobile là **luôn re-locate phần tử sau khi chuyển màn hình**.

## 3. Đóng góp & trả lời câu hỏi phần đọc của từng thành viên
- **Đoàn Nam Anh (A46489 – Nhóm trưởng):** Điều phối nhánh `week-07`, review các PR `#t07-*`, kiểm chứng chạy thật trên máy ảo `Pixel_API_30` với Appium 3.9.0.
- **Đoàn Ngọc Huy (A46445):** Thiết kế 5 ca kiểm thử trong `tuan-07/testcases.md` trước khi viết mã; đối chiếu đủ 7 API bắt buộc. Trả lời phần đọc: `visibility_of_element_located` chỉ yêu cầu phần tử hiển thị trên màn hình, còn `element_to_be_clickable` yêu cầu thêm trạng thái `enabled=true` sẵn sàng nhận thao tác chạm.
- **Phạm Hùng (A43714):** Viết TC01 & TC02 áp dụng `mobile: scrollGesture` và `AppiumBy.ANDROID_UIAUTOMATOR` (`UiScrollable().scrollIntoView(...)`) để cuộn tìm `Sauce Labs Onesie` nằm ngoài viewport 320x640 rồi đối chiếu giá `$7.99` và thêm vào giỏ.
- **Nguyễn Bá Tùng Bách (A45575):** Viết TC03 (`test-BACK TO PRODUCTS` + `driver.back()`), TC04 (`StaleElementReferenceException`) và TC05 (ca âm `TimeoutException`).
- **Đặng Hoàng Nam (A45514):** Thực thi kiểm thử, chụp 5 ảnh minh chứng thật, xuất `tuan-07/anh/report.html` và tổng hợp ghi chú tuần.

## 4. Ghi chú sử dụng AI
- **Đã hỏi AI:** Cú pháp chuẩn của `mobile: scrollGesture` trong UiAutomator2 và nguyên nhân phần tử React Navigation chỉ phát sinh `StaleElementReferenceException` khi pop màn hình.
- **Kiểm chứng:** Đã kiểm thử trực tiếp trên `Pixel_API_30` xác nhận `back_btn.is_displayed()` và `detail_title.text` đều ném đúng `StaleElementReferenceException` sau `driver.back()`.
