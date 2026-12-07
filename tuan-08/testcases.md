# KỊCH BẢN KIỂM THỬ TỰ ĐỘNG – TUẦN 08 (TEAM A1)

- **Học phần:** Kiểm thử phần mềm – Thực hành kiểm thử tự động (INT1401)
- **Nhóm thực hiện:** Nhóm A1 (App Testing Team 1 / N01)
- **Chức năng 3:** Màn DRAWING & hộp thoại quyền (`Swag Labs – Menu → DRAWING`) + Báo cáo HTML toàn bộ
- **Mục tài liệu Selenium-Python:** `7.2 Action Chains`, `3.5 Popup dialogs`, `7.20 WebElement`

---

## 1. Danh sách 5 Test Cases chi tiết

| Mã TC | Tên ca kiểm thử | Loại | Các bước thực hiện | Dữ liệu đầu vào | Kết quả mong đợi |
| :---: | :--- | :---: | :--- | :--- | :--- |
| **TC01** | Vẽ nét bằng `ActionBuilder` + `PointerInput (touch)` & so sánh `element.screenshot()` | Tích cực | 1. Mở `Menu → DRAWING`, tìm vùng vẽ (`signature-pad`)<br>2. Chụp ảnh phần tử trước khi vẽ (`tc01_canvas_before.png`)<br>3. Dùng `ActionBuilder` + `PointerInput(touch)` gọi `move_to`, `pointer_down`, `move_to`, `pointer_up` vẽ nét chữ Z<br>4. Chờ nội dung ảnh phần tử đổi và lưu `tc01_canvas_after.png` | Tọa độ offset tương đối trên `signature-pad` | Dữ liệu PNG của phần tử canvas trước và sau khi vẽ khác nhau, nét vẽ hiển thị rõ |
| **TC02** | Vẽ bằng `mobile: dragGesture` và xóa sạch bằng nút `CLEAR` | Tích cực | 1. Gọi `execute_script("mobile: dragGesture", ...)` vẽ đường chéo trên canvas<br>2. Lưu `element.screenshot()` trước khi xóa (`tc02_before_clear.png`)<br>3. Bấm `test-CLEAR` và chờ canvas cập nhật<br>4. Lưu `element.screenshot()` sau khi xóa (`tc02_after_clear.png`) | Tọa độ kéo trên `signature-pad` | Nét vẽ xuất hiện khi drag và bị xóa hoàn toàn khi bấm `CLEAR` |
| **TC03** | Bấm `SAVE` và từ chối hộp thoại quyền lưu trữ (`alert.dismiss()`) | Tiêu cực | 1. Vẽ nét trên canvas rồi bấm `test-SAVE`<br>2. Chờ hộp thoại quyền Android bằng `EC.alert_is_present()`, lấy `driver.switch_to.alert` và gọi `alert.dismiss()`<br>3. Chờ hộp thoại phản hồi thứ 2 và kiểm tra thông báo từ chối quyền rồi bấm OK (`accept()`) | Từ chối quyền (Deny) | Hộp thoại 1 chứa `"Allow Swag Labs Mobile App"`; hộp thoại 2 chứa `"Grant me permission to save the drawing"` |
| **TC04** | Bấm `SAVE`, cấp quyền (`alert.accept()`) và xác nhận hộp thoại `Save drawing` | Tích cực | 1. Vẽ nét trên canvas rồi bấm `test-SAVE`<br>2. Cấp quyền qua `switch_to.alert.accept()`<br>3. Chờ hộp thoại thông báo lưu thành công qua `EC.alert_is_present()`<br>4. Kiểm tra `alert.text` chứa `"Drawing saved successfully to gallery"` rồi `accept()` | Cấp quyền (Allow) → OK | Lưu bản vẽ vào thư viện thành công, xác nhận đúng nội dung cả 2 hộp thoại |
| **TC05** | Bấm `SAVE` khi canvas trống không hiển thị hộp thoại (`NoAlertPresentException` / `TimeoutException`) | Biên / Tiêu cực | 1. Bấm `test-CLEAR` đảm bảo canvas trống hoàn toàn<br>2. Bấm `test-SAVE`<br>3. Kiểm chứng không có alert xuất hiện trong 2 giây và `driver.switch_to.alert` ném `NoAlertPresentException` | Canvas trống (chưa vẽ) | Không bật hộp thoại lưu; bắt đúng `TimeoutException` và `NoAlertPresentException` |

---

## 2. Đối chiếu 8 Hàm / Lớp bắt buộc của Tuần 8 (Team A1)

| Hàm / Lớp bắt buộc | Vị trí áp dụng | Vai trò kỹ thuật |
| :--- | :--- | :--- |
| `ActionBuilder` | `ActionBuilder(self.driver, mouse=touch_input)` | Xây dựng chuỗi thao tác W3C Actions cho cảm ứng di động |
| `PointerInput (touch)` | `PointerInput(interaction.POINTER_TOUCH, "finger")` | Định nghĩa nguồn con trỏ cảm ứng ngón tay (touch) |
| `pointer_down` | `actions.pointer_action.pointer_down()` | Chạm đầu ngón tay xuống bề mặt canvas để bắt đầu nét vẽ |
| `move_to` | `actions.pointer_action.move_to(canvas, x, y)` | Di chuyển đầu ngón tay tương đối theo tâm phần tử `signature-pad` |
| `pointer_up` | `actions.pointer_action.pointer_up()` | Nhấc ngón tay lên để kết thúc nét vẽ |
| `execute_script (mobile: dragGesture)` | `self.driver.execute_script("mobile: dragGesture", {...})` | Kéo-vẽ trực tiếp bằng cử chỉ native của UiAutomator2 |
| `switch_to.alert` | `alert = self.driver.switch_to.alert` | Đọc nội dung, đồng ý (`accept`) và từ chối (`dismiss`) hộp thoại quyền/thông báo |
| `screenshot (element)` | `canvas.screenshot(...)` | Chụp ảnh riêng phần tử canvas để đối chiếu thay đổi trước/sau vẽ và xóa |
