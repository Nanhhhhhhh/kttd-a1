# Ghi chú Tuần 8 – Nhóm A1 (Màn DRAWING, Hộp thoại quyền & Báo cáo HTML tổng)

## 1. Kết quả chạy gộp bộ kiểm thử T6–T8
- **Chạy riêng Tuần 8 (`tuan-08/test_ve_va_quyen.py`):** **5 / 5 PASSED** trong **51.61s** → `tuan-08/anh/report.html`.
- **Chạy gộp toàn bộ T6 + T7 + T8 bằng một lệnh:**
  ```bash
  pytest -v tuan-06/test_sap_xep_san_pham.py tuan-07/test_chi_tiet_san_pham.py tuan-08/test_ve_va_quyen.py --html=tuan-08/report.html --self-contained-html
  ```
  Kết quả: **16 / 16 PASSED** trong **139.82s**, không có ca lỗi hay không ổn định (flaky).

## 2. Phát hiện kỹ thuật quan trọng trong quá trình thực nghiệm
1. **HTML ID trong WebView (`signature-pad`):** Trên màn `DRAWING`, vùng vẽ nằm trong Android `WebView` có `resource-id="signature-pad"` (không có tiền tố `com.swaglabsmobileapp:id/`). Dùng `AppiumBy.ID` sẽ bị UiAutomator2 tự ghép tiền tố package gây lỗi `NoSuchElementError`; giải pháp đúng là dùng XPath `//android.view.View[@resource-id='signature-pad']`.
2. **Chuỗi hộp thoại quyền Android (Permission Rationale):** Khi TC03 bấm `Deny` một lần (`alert.dismiss()`), Swag Labs hiện thông báo `"Grant me permission to save the drawing"`. Ở lần bấm `SAVE` tiếp theo (TC04), Android kích hoạt cờ `shouldShowRequestPermissionRationale`, dẫn đến chuỗi 3 hộp thoại liên tiếp: *Drawing download permission (Rationale)* → *Allow Swag Labs Mobile App...* → *Save drawing (thành công)*.
3. **Đồng bộ canvas không dùng `time.sleep`:** Dùng điều kiện chờ tùy biến `WebDriverWait(driver, 8).until(lambda d: canvas.screenshot_as_png != before_png)` vừa loại bỏ chờ cứng, vừa xác thực trực tiếp dữ liệu điểm ảnh.

## 3. Đóng góp & trả lời câu hỏi phần đọc của từng thành viên
- **Phạm Hùng (A43714):** Thiết kế 5 kịch bản kiểm thử trong `tuan-08/testcases.md`, đối chiếu đủ 8 hàm bắt buộc.
- **Đặng Hoàng Nam (A45514):** Cài đặt TC01 (`ActionBuilder`, `PointerInput(POINTER_TOUCH)`, `move_to`, `pointer_down`, `pointer_up`, `element.screenshot`) và TC02 (`execute_script("mobile: dragGesture", ...)` + `CLEAR`).
- **Đoàn Ngọc Huy (A46445):** Cài đặt TC03–TC05 xử lý đầy đủ hộp thoại quyền Android, hộp thoại rationale, hộp thoại lưu thành công và trường hợp biên canvas trống (`NoAlertPresentException`).
- **Nguyễn Bá Tùng Bách (A45575):** Trả lời phần đọc `pytest-html`: cờ `--self-contained-html` nhúng toàn bộ CSS/JS vào một file `.html` duy nhất giúp gửi cho giảng viên hoặc mở trên bất kỳ trình duyệt nào mà không mất định dạng.
- **Đoàn Nam Anh (A46489 – Nhóm trưởng):** Chạy gộp bộ 16 test T6–T8 xuất `tuan-08/report.html`, rà soát PR các nhánh `t08-*` và gộp `week-08` vào `main`.

## 4. Ghi chú sử dụng AI
- **Đã hỏi AI:** Cách vẽ nhiều đoạn thẳng liên tục trên màn hình cảm ứng bằng W3C `ActionBuilder` + `PointerInput(POINTER_TOUCH)` và cách xác định nguyên nhân `AppiumBy.ID` không tìm thấy `signature-pad`.
- **Kiểm chứng:** Ảnh phần tử `tc01_canvas_after.png` hiển thị rõ nét chữ Z màu đỏ trên vùng vẽ; toàn bộ 16/16 test chạy pass trên `Pixel_API_30`.
