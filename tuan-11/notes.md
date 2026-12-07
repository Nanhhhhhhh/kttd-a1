# Ghi chú Tuần 11 – Nhóm A1 (Page Object Model & Kiểm chứng Ổn định 3 Lần)

## 1. Kiến trúc Page Object Model theo Mục 6.1–6.4 Selenium-Python
- **`locators.py` (6.4 Locators):** Gom toàn bộ locator của 6 màn hình (`LoginLocators`, `ProductsLocators`, `ProductDetailLocators`, `MenuLocators`, `DrawingLocators`, `CartLocators`) vào một nơi duy nhất. Nếu ứng dụng đổi `content-desc` hay cấu trúc XPath, nhóm chỉ cần sửa đúng 1 dòng trong `locators.py`.
- **`pages/base_page.py` (6.2 & 6.3):** Xây dựng `BasePage` (bọc `WebDriverWait`, `find_visible`, `find_clickable`, `scroll_screen`, `rotate_and_wait`, `save_screenshot`) và Python descriptor `BasePageElement` (cho phép gán `self.username_input = username` theo đúng mục 6.3 Page elements).
- **5 lớp `<Trang>Page`:** `LoginPage`, `ProductsPage`, `ProductDetailPage`, `DrawingPage`, `CartPage`.
- **`conftest.py` (`pytest fixture`):** Cung cấp 3 fixture `app_driver`, `logged_in_driver`, `rotation_driver` ở phạm vi `module`, giúp code test ngắn gọn, không lặp lại phần khởi tạo/đóng driver.

## 2. Sửa lỗi thực tế phát sinh khi tái cấu trúc POM
- Ở lần chạy thử đầu tiên (17/18 PASSED), `ProductsPage.open_first_product()` gặp `IndexError` trong `test_06_orientation.py` vì ở chế độ ngang letterbox (chiều cao khung nhìn `PRODUCTS` chỉ còn 171px), `test-Item title` đã xuất hiện nhưng `test-Price` vẫn nằm ngoài viewport. Sau khi xử lý kiểm tra an toàn `prices[0].text.strip() if prices else ""`, toàn bộ 18 ca pass liên tiếp **3/3 lần (54/54 lượt)**.

## 3. Đóng góp của từng thành viên
- **Đoàn Nam Anh (A46489 – Nhóm trưởng):** Thiết kế kiến trúc POM (`locators.py`, `BasePage`, `BasePageElement`, `conftest.py`), điều phối 4 nhánh `t11-*` và rà soát 3 lần chạy ổn định.
- **Nguyễn Bá Tùng Bách (A45575):** Xây dựng `LoginPage`, `test_01_login.py` (3 kịch bản Đăng nhập: bỏ trống mật khẩu, `locked_out_user`, đăng nhập chuẩn) và `test_02_sort.py`.
- **Đoàn Ngọc Huy (A46445):** Xây dựng `ProductsPage`, `ProductDetailPage` và `test_03_product_detail.py`.
- **Phạm Hùng (A43714):** Xây dựng `CartPage`, `test_05_cart.py` và rà soát độ ổn định khi chạy lặp.
- **Đặng Hoàng Nam (A45514):** Xây dựng `DrawingPage`, `test_04_drawing.py`, `test_06_orientation.py`, tổng hợp `run_log.md` và 3 báo cáo HTML.

## 4. Ghi chú sử dụng AI
- **Đã hỏi AI:** Cách hiện thực Python descriptor `BasePageElement` đúng mục 6.3 Selenium-Python cho Appium và thiết kế scope `module` cho `pytest.fixture` nhằm tối ưu thời gian chạy 3 lần liên tiếp mà vẫn đảm bảo tách biệt trạng thái giữa các chức năng.
- **Kiểm chứng:** Thực thi thật 3 lần liên tiếp đạt 18/18 PASSED cả 3 lần (`124.01s`, `125.26s`, `123.40s`), chứng minh kiến trúc POM vừa gọn gàng vừa ổn định tuyệt đối.
