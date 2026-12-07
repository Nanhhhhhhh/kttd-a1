# Ghi chú Tuần 6 – Nhóm A1 (Sắp xếp sản phẩm & Chuyên đề Waits/Locators/Exceptions)

## 1. Điều đã học & đóng góp của từng thành viên

- **Đoàn Nam Anh (A46489 – Nhóm trưởng):**
  - Hiểu rõ quy trình thiết lập kho mã GitHub chuẩn (bảo vệ nhánh `main`, tạo Milestone, Labels, Issues và ghép PR từ nhánh con vào `week-06` rồi vào `main`).
  - Nắm được cách khởi tạo phiên Appium 3.x với `UiAutomator2Options` và `webdriver.Remote`, đồng thời chuẩn hóa lại code Tuần 6 để loại bỏ hoàn toàn `MockAppiumDriver` và `time.sleep`, chạy thực nghiệm 100% trên máy ảo `Pixel_API_30`.

- **Nguyễn Bá Tùng Bách (A45575):**
  - Thiết kế 6 kịch bản kiểm thử trước khi viết code (`tuan-06/testcases.md`), phân tách rõ luồng tích cực (TC01–TC05) và luồng ngoại lệ (TC06).
  - Trả lời câu hỏi phần đọc (Mục 5.1 & 5.2): *Explicit Wait* thăm dò theo điều kiện cụ thể (như `visibility_of_element_located`, `element_to_be_clickable`) từng 500ms, còn *Implicit Wait* áp dụng toàn cục và chỉ kiểm tra sự tồn tại trong DOM; trộn hai loại wait dễ gây cộng dồn thời gian chờ bất ngờ.

- **Đoàn Ngọc Huy (A46445):**
  - Triển khai kiểm thử sắp xếp tên A–Z và Z–A dùng `AppiumBy.ACCESSIBILITY_ID` (`test-Item title`) kết hợp `find_elements`.
  - Nhận thấy trên màn hình di động 320x640, `find_elements` chỉ trả về các phần tử đang hiển thị trong viewport; do đó cần khẳng định `len >= 2` và đối chiếu thêm phần tử đứng đầu (`Sauce Labs Backpack` cho A–Z, `Test.allTheThings() T-Shirt (Red)` cho Z–A) để đảm bảo test không bao giờ pass rỗng.

- **Phạm Hùng (A43714):**
  - Triển khai kiểm thử sắp xếp theo giá tăng/giảm, xử lý chuỗi tiền tệ `$29.99` → `float(29.99)` trước khi so sánh bằng `sorted(...)`.
  - Trả lời câu hỏi phần đọc (Mục 7.5): Trên Android/Appium ưu tiên `AppiumBy.ACCESSIBILITY_ID` (`content-desc`) vì nhanh, ổn định và không phụ thuộc cấu trúc XML như XPath.

- **Đặng Hoàng Nam (A45514):**
  - Cài đặt TC05 (`EC.visibility_of_element_located`) và TC06 (`TimeoutException`), đồng thời tạo báo cáo `pytest-html` và ảnh minh chứng trong `tuan-06/anh/`.
  - Ghi nhận bài học quan trọng khi chuẩn hóa TC06: phải đặt `implicitly_wait(0)` trước khi kiểm tra `TimeoutException` ngắn (2s) để tránh xung đột với `implicitly_wait(3)`.

## 2. Ghi nhận góp ý & cải thiện sau chuẩn hóa Tuần 6
1. **Bỏ `MockAppiumDriver`:** Phiên bản đầu có lớp giả lập fallback dễ gây hiểu nhầm kết quả chạy; đã loại bỏ để mọi ca kiểm thử đều chạy thật trên Android Emulator `Pixel_API_30` + Appium.
2. **Bỏ `time.sleep(DEMO_PAUSE)`:** Thay thế hoàn toàn bằng `WebDriverWait` + `EC.invisibility_of_element_located` / `EC.visibility_of_element_located` để tuân thủ tiêu chuẩn không dùng chờ cứng.
3. **Bổ sung kiểm chứng phần tử đầu danh sách:** Ngoài so sánh `sorted(...)`, kiểm tra trực tiếp sản phẩm/giá đầu tiên (`$7.99`, `$49.99`, `Sauce Labs Backpack`, `Test.allTheThings() T-Shirt (Red)`) nhằm chống pass giả.

## 3. Ghi chú sử dụng AI
- **Đã hỏi AI:** Cách đồng bộ việc đóng modal sắp xếp trong React Native Android không cần `time.sleep` và cách tránh Mixing Waits khi test `TimeoutException`.
- **Kiểm chứng:** Thử chạy thực tế với `EC.invisibility_of_element_located` trên máy ảo `Pixel_API_30` cho thấy danh sách cập nhật tức thì và 6/6 test pass ổn định.
