# Tổng kết học phần Thực hành Kiểm thử Tự động (Tuần 6 – Tuần 11) – Nhóm A1

## 1. Ba điều nhóm học được quan trọng nhất
1. **Làm chủ kiểm thử Mobile thực tế với Appium & UiAutomator2 (không dùng Mock hay `time.sleep`):** Hiểu rõ luồng hoạt động từ Python client → Appium Server → UiAutomator2 → Android Emulator, biết cách thay toàn bộ chờ cứng bằng `WebDriverWait`, `expected_conditions` và điều kiện chờ tùy biến.
2. **Tư duy kiến trúc Page Object Model (POM) & `pytest fixture`:** Tách biệt rõ `locators.py`, `BasePage`/`BasePageElement`, từng lớp `<Trang>Page` và tệp kịch bản kiểm thử giúp bộ 18 test cases sạch, tái sử dụng cao và chạy ổn định 3 lần liên tiếp (54/54 PASSED).
3. **Kỷ luật làm việc nhóm trên GitHub:** Quản lý công việc theo Milestones, Labels, Issues, phân nhánh `week-XX` / `tXX-*`, mở Pull Request và giữ nguyên nhánh tuần giúp theo dõi tiến độ minh bạch và hạn chế xung đột mã nguồn.

## 2. Một điều còn thấy khó
- **Đặc thù khác biệt giữa Native View, React Navigation và WebView trên Android:** Các hành vi đặc biệt như `resource-id` không có tiền tố package trong WebView (`signature-pad`), cơ chế giữ màn hình cũ trên stack khi push của React Navigation, hay khóa hướng màn hình trong `AndroidManifest.xml` đòi hỏi phải kiểm tra trực tiếp cây XML và `adb dumpsys` mới xử lý chính xác được.

## 3. Một điều muốn tìm hiểu thêm
- **Tích hợp CI/CD (GitHub Actions) & chạy song song nhiều thiết bị Android (Appium Grid / Device Farm):** Tự động khởi chạy bộ kiểm thử POM trên nhiều cấu hình API level khác nhau mỗi khi nhóm mở Pull Request.

## 4. Ý kiến đóng góp của từng thành viên
- **Đoàn Nam Anh (A46489):** Học được cách thiết kế khung POM gọn nhẹ và kiểm soát chất lượng PR; muốn tìm hiểu thêm về GitHub Actions chạy Android Emulator tự động.
- **Nguyễn Bá Tùng Bách (A45575):** Nắm vững sự khác biệt giữa Explicit/Implicit Wait và cơ chế `StaleElementReferenceException`; thấy phần khó nhất là đồng bộ trạng thái chuyển màn hình nhanh trên React Native.
- **Đoàn Ngọc Huy (A46445):** Hiểu sâu hơn về chuỗi hộp thoại quyền Android (`PermissionsAndroid` Rationale) và cách tổ chức `ProductsPage`/`ProductDetailPage`; muốn tìm hiểu thêm về kiểm thử iOS XCUITest song song với Android.
- **Phạm Hùng (A43714):** Tự tin viết XPath kết hợp `find_elements` và `UiScrollable` cho các màn danh sách dài như `PRODUCTS` và `YOUR CART`; muốn tìm hiểu thêm về kiểm thử hiệu năng (CPU/RAM) trên Appium.
- **Đặng Hoàng Nam (A45514):** Học được kỹ thuật W3C `ActionBuilder`/`PointerInput`, chụp ảnh phần tử đối chiếu pixel và phát hiện lỗi thực tế khi xoay màn hình; muốn tìm hiểu thêm về kiểm thử hồi quy giao diện bằng so sánh ảnh tự động (Visual Regression Testing).
