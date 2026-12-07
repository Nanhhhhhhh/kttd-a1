# Ghi chú Tuần 9 – Nhóm A1 (Màn giỏ hàng – YOUR CART)

## 1. Kết quả thực thi kiểm thử Tuần 9
- **Bộ kiểm thử (`tuan-09/test_gio_hang.py`):** **5 / 5 PASSED** trong **36.09s** ngay ở lần chạy đầu tiên trên máy ảo `Pixel_API_30` + Appium 3.9.0.
- Toàn bộ 5 ca đều chạy thật, không dùng `time.sleep`, đồng bộ chuyển trạng thái bằng `WebDriverWait` + `EC.visibility_of_element_located` và điều kiện chờ tùy biến cho huy hiệu giỏ hàng.

## 2. Lưu ý kỹ thuật về XPath & cây phần tử trên `YOUR CART`
- Trên màn `YOUR CART`, các nhãn tên sản phẩm, mô tả, đơn giá và số lượng không có `content-desc` riêng mà nằm bên trong các `ViewGroup` cha (`test-Description`, `test-Price`, `test-Amount`). Kết hợp `By.XPATH` (`//android.view.ViewGroup[@content-desc='test-Description']/android.widget.TextView[1]`) với `find_elements` giúp trích xuất chính xác từng cột dữ liệu.
- Vì màn hình giả lập có kích thước `320x640`, khi có 2 sản phẩm trở lên thì món thứ 2 và nút `CONTINUE SHOPPING` / `CHECKOUT` nằm ngoài khung nhìn; hàm `_scroll_to_cart_action` tự động cuộn trong `test-Cart Content` đến khi nút hiển thị giúp tránh lỗi click hụt.

## 3. Đóng góp của từng thành viên
- **Đặng Hoàng Nam (A45514):** Thiết kế 5 ca kiểm thử trong `tuan-09/testcases.md` bao phủ trạng thái biên (giỏ rỗng, xóa món cuối) và luồng nghiệp vụ chính.
- **Nguyễn Bá Tùng Bách (A45575):** Cài đặt TC01 (giỏ trống) và TC02 (thêm 2 sản phẩm, đối chiếu tên/số lượng/đơn giá qua `By.XPATH` + `find_elements`).
- **Phạm Hùng (A43714):** Cài đặt TC03 (xóa 1 món cập nhật badge `"2"` → `"1"`), TC04 (`CONTINUE SHOPPING` bảo toàn giỏ & điều hướng `CHECKOUT`) và TC05 (xóa món cuối về giỏ rỗng).
- **Đoàn Ngọc Huy (A46445):** Thực thi kiểm thử, chụp 5 ảnh minh chứng thật, xuất `tuan-09/anh/report.html` và ghi chú tuần.
- **Đoàn Nam Anh (A46489 – Nhóm trưởng):** Quản lý nhánh `week-09`, review 4 PR nhánh con và gộp vào `main`.

## 4. Ghi chú sử dụng AI
- **Đã hỏi AI:** Cách viết biểu thức XPath ngắn gọn cho phần tử con bên trong `ViewGroup[@content-desc=...]` và kiểm tra trường hợp huy hiệu giỏ hàng biến mất hoàn toàn khi số lượng về 0.
- **Kiểm chứng:** Kiểm tra thực tế bằng `find_elements` trả về danh sách rỗng `[]` (không ném `NoSuchElementException`), giúp khẳng định `assertIsNone(self._get_cart_badge_text())` gọn gàng và ổn định.
