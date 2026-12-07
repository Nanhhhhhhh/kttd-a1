# BÁO CÁO TỔNG HỢP THỰC HÀNH KIỂM THỬ TỰ ĐỘNG (TUẦN 6 – TUẦN 11)

**Học phần:** Kiểm thử phần mềm – Thực hành kiểm thử tự động (`INT1401`)  
**Nhóm thực hiện:** Team **A1** (App Testing Team 1 / Nhóm N01)  
**Đối tượng kiểm thử (AUT):** Ứng dụng di động Android **Swag Labs** (`com.swaglabsmobileapp`, APK `v2.7.1`)  
**Công nghệ sử dụng:** Appium `3.9.0` · UiAutomator2 `8.7.2` · Appium-Python-Client `>=4.0` · Selenium `>=4.20` · pytest `8.4.2` · pytest-html `4.2.0`  
**Kho mã nguồn GitHub:** https://github.com/Nanhhhhhhh/kttd-a1  

---

## Mục lục

1. [Tổng quan dự án, nhóm thực hiện & môi trường thực nghiệm](#1-tổng-quan-dự-án-nhóm-thực-hiện--môi-trường-thực-nghiệm)
2. [Kiến trúc kiểm thử tự động Mobile với Appium & UiAutomator2](#2-kiến-trúc-kiểm-thử-tự-động-mobile-với-appium--uiautomator2)
3. [Bảng tổng hợp lộ trình & kết quả thực thi Tuần 6 – Tuần 11](#3-bảng-tổng-hợp-lộ-trình--kết-quả-thực-thi-tuần-6--tuần-11)
4. [Tuần 6 – Chuyên đề Waits/Locators/Exceptions & Chức năng 1: Sắp xếp sản phẩm](#4-tuần-6--chuyên-đề-waitslocatorsexceptions--chức-năng-1-sắp-xếp-sản-phẩm)
5. [Tuần 7 – Chờ đúng lúc & Chức năng 2: Chi tiết sản phẩm và quay lại](#5-tuần-7--chờ-đúng-lúc--chức-năng-2-chi-tiết-sản-phẩm-và-quay-lại)
6. [Tuần 8 – API nâng cao, Chức năng 3: Màn DRAWING & Hộp thoại quyền + Báo cáo HTML](#6-tuần-8--api-nâng-cao-chức-năng-3-màn-drawing--hộp-thoại-quyền--báo-cáo-html)
7. [Tuần 9 – Chức năng 4: Màn giỏ hàng (YOUR CART)](#7-tuần-9--chức-năng-4-màn-giỏ-hàng-your-cart)
8. [Tuần 10 – Chức năng 5: Xoay màn hình (Portrait / Landscape)](#8-tuần-10--chức-năng-5-xoay-màn-hình-portrait--landscape)
9. [Tuần 11 – Tái cấu trúc toàn bộ theo Page Object Model (POM) & Kiểm chứng ổn định 3 lần](#9-tuần-11--tái-cấu-trúc-toàn-bộ-theo-page-object-model-pom--kiểm-chứng-ổn-định-3-lần)
10. [Tổng hợp lỗi thực tế & phát hiện kỹ thuật trên Swag Labs v2.7.1](#10-tổng-hợp-lỗi-thực-tế--phát-hiện-kỹ-thuật-trên-swag-labs-v271)
11. [Ma trận truy vết 100% API bắt buộc theo phân công Team A1](#11-ma-trận-truy-vết-100-api-bắt-buộc-theo-phân-công-team-a1)
12. [Quy trình làm việc nhóm trên GitHub (T6 – T11)](#12-quy-trình-làm-việc-nhóm-trên-github-t6--t11)
13. [Bài học kinh nghiệm, đánh giá sử dụng AI & hướng phát triển](#13-bài-học-kinh-nghiệm-đánh-giá-sử-dụng-ai--hướng-phát-triển)

---

## 1. Tổng quan dự án, nhóm thực hiện & môi trường thực nghiệm

### 1.1. Danh sách thành viên & phân công xoay vòng (Tuần 6 – Tuần 11)

| STT | Mã sinh viên | Họ và tên | Vai trò chính | Phân công nổi bật qua các tuần (T6 → T11) |
| :-: | :-: | :--- | :--- | :--- |
| 1 | `A46489` | **Đoàn Nam Anh** | Nhóm trưởng | Quản trị repo `kttd-a1`, bảo vệ nhánh `main`, tạo Milestones/Issues/Labels, rà soát PR, chuẩn hóa T6, xây dựng lõi POM (`locators.py`, `BasePage`, `conftest.py`) |
| 2 | `A45575` | **Nguyễn Bá Tùng Bách** | Kỹ sư kiểm thử | Thiết kế testcases T6 & T10; code điều hướng `back()`/`StaleElementReferenceException` (T7); báo cáo `pytest-html` (T8); giỏ trống & thêm nhiều món (T9); `LoginPage` & `test_01_login`/`test_02_sort` (T11) |
| 3 | `A46445` | **Đoàn Ngọc Huy** | Kỹ sư kiểm thử | Code sắp xếp A–Z/Z–A (T6); thiết kế testcases T7; xử lý chuỗi hộp thoại `switch_to.alert` (T8); thực thi & tổng hợp T9; xoay màn hình `PRODUCTS` (T10); `ProductsPage`, `ProductDetailPage` & `test_03` (T11) |
| 4 | `A43714` | **Phạm Hùng** | Kỹ sư kiểm thử | Code sắp xếp giá tăng/giảm (T6); `scrollGesture` & `UiScrollable` (T7); thiết kế testcases T8; xóa món & `CHECKOUT` (T9); chạy thực nghiệm T10; `CartPage` & `test_05_cart` (T11) |
| 5 | `A45514` | **Đặng Hoàng Nam** | Kỹ sư kiểm thử | Explicit Wait & `TimeoutException` (T6); thực thi & báo cáo T7; `ActionBuilder`/`PointerInput`/`dragGesture`/`element.screenshot()` (T8); thiết kế testcases T9; xoay màn Chi tiết & lỗi recreate Activity (T10); `DrawingPage`, `test_04`, `test_06` & `run_log.md` (T11) |

### 1.2. Môi trường thực nghiệm 100% thiết bị giả lập thật (không dùng Mock, không dùng `time.sleep`)

Toàn bộ các ca kiểm thử từ Tuần 6 đến Tuần 11 đều được thực thi **trực tiếp trên máy ảo Android thật** (không sử dụng trình điều khiển giả lập `MockAppiumDriver` và không dùng lệnh chờ cứng `time.sleep`):

| Thành phần | Phiên bản / Cấu hình thực tế |
| :--- | :--- |
| Hệ điều hành máy chạy | macOS `15.7.7` (Apple Silicon ARM64) |
| Ngôn ngữ & Framework | Python `3.13.9` · `pytest 8.4.2` · `pytest-html 4.2.0` |
| Appium Server & Driver | Appium `3.9.0` (`http://127.0.0.1:4723`) · `uiautomator2@8.7.2` |
| Thiết bị kiểm thử | Android Emulator `Pixel_API_30` (Android 11 / API 30, khung nhìn `320×640`) |
| Ứng dụng kiểm thử (AUT) | Swag Labs Mobile App (`apps/SauceLabs_Sample_App.apk`, `com.swaglabsmobileapp`, `v2.7.1`) |
| Tài khoản kiểm thử | `standard_user` / `secret_sauce` · `locked_out_user` / `secret_sauce` |

---

## 2. Kiến trúc kiểm thử tự động Mobile với Appium & UiAutomator2

```mermaid
flowchart LR
    A["Mã kiểm thử Python<br/>(pytest + POM / Appium-Python-Client)"] -- "HTTP JSON (W3C WebDriver)" --> B["Appium Server v3.9.0<br/>(127.0.0.1:4723)"]
    B -- "UiAutomator2 Driver v8.7.2" --> C["ADB & UiAutomator2 Server<br/>trên Emulator Pixel_API_30"]
    C -- "Accessibility & Input Events" --> D["Ứng dụng Android Swag Labs<br/>(com.swaglabsmobileapp v2.7.1)"]
    D -- "XML UI Tree / Screenshot / Alert" --> C
    C --> B
    B -- "Kết quả & Ảnh chụp" --> E["Báo cáo pytest-html<br/>(--self-contained-html) & anh/*.png"]
```

- **Lớp Client (Python):** Viết kịch bản bằng `Appium-Python-Client` (kế thừa giao thức W3C WebDriver của Selenium 4) và chạy bằng `pytest`.
- **Lớp Trung gian (Appium Server):** Tiếp nhận yêu cầu HTTP REST và định tuyến tới driver `UiAutomator2`.
- **Lớp Thực thi trên Android:** `UiAutomator2` chạy trên máy ảo `Pixel_API_30` để truy vấn cây giao diện (`content-desc`, `resource-id`, `XPath`, `UiSelector`), thực hiện thao tác chạm/cuộn/vẽ/xoay màn hình và thu ảnh minh chứng.

---

## 3. Bảng tổng hợp lộ trình & kết quả thực thi Tuần 6 – Tuần 11

| Tuần | Nhánh GitHub | Chức năng / Chủ đề | Số TC | Kết quả thực nghiệm thật | Thời gian chạy | Báo cáo HTML |
| :-: | :--- | :--- | :-: | :-: | :-: | :--- |
| **T6** | `week-06` | Sắp xếp sản phẩm (`PRODUCTS`) + Chuyên đề Waits/Locators/Exceptions | 6 | **6 / 6 PASSED** | `29.63s` | `tuan-06/anh/report.html` |
| **T7** | `week-07` | Chi tiết sản phẩm & quay lại (`scrollGesture`, `ANDROID_UIAUTOMATOR`, `back`, `StaleElement`) | 5 | **5 / 5 PASSED** | `51.25s` | `tuan-07/anh/report.html` |
| **T8** | `week-08` | Màn `DRAWING` & hộp thoại quyền (`ActionBuilder`, `dragGesture`, `alert`, `element.screenshot`) + Báo cáo tổng | 5 *(+16 gộp)* | **5 / 5 PASSED** *(16/16 gộp)* | `51.61s` *(139.82s)* | `tuan-08/anh/report.html` & `tuan-08/report.html` |
| **T9** | `week-09` | Màn giỏ hàng `YOUR CART` (trống, thêm 2 món, xóa, `CONTINUE SHOPPING`, `CHECKOUT`) | 5 | **5 / 5 PASSED** | `36.09s` | `tuan-09/anh/report.html` |
| **T10** | `week-10` | Xoay màn hình `Portrait / Landscape` (`PRODUCTS`, Chi tiết, phát hiện lỗi recreate & khóa Manifest) | 5 | **5 / 5 PASSED** | `50.74s` | `tuan-10/anh/report.html` |
| **T11** | `week-11` | **Page Object Model (POM)** cho Đăng nhập + 5 chức năng (T6–T10), **chạy ổn định 3 lần liên tiếp** | **18 × 3** | **54 / 54 PASSED** *(18/18 × 3)* | `124.01s` / `125.26s` / `123.40s` | `tuan-11/anh/report_run1..3.html` & `tuan-11/report.html` |

> **Tổng cộng trong toàn đợt thực hành (T6–T11):** **26 ca kiểm thử độc lập theo tuần (T6–T10)** + **18 ca kiểm thử tái cấu trúc theo POM (T11, chạy lặp 3 lần = 54 lượt)** — tỷ lệ thành công **100%**, **0 ca lỗi ngẫu nhiên (flaky)**.

---

## 4. Tuần 6 – Chuyên đề Waits/Locators/Exceptions & Chức năng 1: Sắp xếp sản phẩm

### 4.1. Nội dung lý thuyết trọng tâm (Selenium-Python `5.1`, `5.2`, `7.5`, `7.1`)
- **Explicit Waits (`5.1`):** Sử dụng `WebDriverWait(driver, timeout).until(EC.<điều_kiện>)` thăm dò cây giao diện theo chu kỳ `500ms` và trả về ngay khi điều kiện thỏa mãn (`EC.visibility_of_element_located`, `EC.element_to_be_clickable`, `EC.invisibility_of_element_located`).
- **Implicit Waits (`5.2`):** `driver.implicitly_wait(seconds)` áp dụng toàn cục cho mọi lệnh tìm phần tử, chỉ kiểm tra sự hiện diện (presence). Tài liệu chính thức cảnh báo **không trộn lẫn** Implicit Wait lớn với Explicit Wait ngắn (tránh cộng dồn độ trễ); vì vậy ở TC06 nhóm tạm đặt `implicitly_wait(0)` trong khối `try...finally` khi kiểm chứng `TimeoutException` 2 giây.
- **Chiến lược định vị (`7.5`):** Ưu tiên `AppiumBy.ACCESSIBILITY_ID` (ánh xạ `content-desc` trên Android) vì nhanh, ngắn gọn và ổn định hơn XPath.
- **Ngoại lệ (`7.1`):** Chủ động kiểm chứng `TimeoutException` khi phần tử không xuất hiện đúng hạn.

### 4.2. Chuẩn hóa mã nguồn & kết quả thực thi (`tuan-06/test_sap_xep_san_pham.py`)
Nhóm đã chuẩn hóa phiên bản Tuần 6 bằng cách loại bỏ toàn bộ `MockAppiumDriver` và `time.sleep(DEMO_PAUSE)`, thay thế bằng `EC.invisibility_of_element_located` sau khi đóng hộp thoại bộ lọc, đồng thời bổ sung kiểm chứng phần tử đứng đầu danh sách để chống pass rỗng.

| Mã TC | Tên ca kiểm thử | Dữ liệu / Điều kiện | Kết quả kỳ vọng | Trạng thái |
| :-: | :--- | :--- | :--- | :-: |
| TC01 | Sắp xếp tên từ A đến Z | `Name (A to Z)` | Danh sách tăng dần A→Z, mục đầu là `Sauce Labs Backpack` | **PASSED** |
| TC02 | Sắp xếp tên từ Z đến A | `Name (Z to A)` | Danh sách giảm dần Z→A, mục đầu là `Test.allTheThings() T-Shirt (Red)` | **PASSED** |
| TC03 | Sắp xếp giá thấp đến cao | `Price (low to high)` | Danh sách giá `float` tăng dần, mục đầu là `$7.99` | **PASSED** |
| TC04 | Sắp xếp giá cao đến thấp | `Price (high to low)` | Danh sách giá `float` giảm dần, mục đầu là `$49.99` | **PASSED** |
| TC05 | Kiểm tra Explicit Wait | `EC.visibility_of_element_located` | Nút `test-Modal Selector Button` hiển thị hợp lệ | **PASSED** |
| TC06 | Kiểm tra `TimeoutException` | `test-NonExistentElement` (2s) | Ném đúng `TimeoutException` (không bị cộng dồn Implicit Wait) | **PASSED** |

- **Kết quả chạy thật trên `Pixel_API_30`:** **6 / 6 PASSED trong `29.63s`**.
- **Minh chứng:** `tuan-06/anh/report.html`, `tuan-06/testcases.md`, `tuan-06/notes.md`.

![Tuần 6 - Sắp xếp A-Z](tuan-06/anh/tc01_sort_az.png) ![Tuần 6 - Sắp xếp giá thấp đến cao](tuan-06/anh/tc03_sort_price_low_high.png)

---

## 5. Tuần 7 – Chờ đúng lúc & Chức năng 2: Chi tiết sản phẩm và quay lại

### 5.1. Nội dung lý thuyết & thí nghiệm chờ (`3.6`, `5.1`, `7.19`, `7.1`)
- **Thí nghiệm có/không có lệnh chờ:** Khi vừa bấm tiêu đề sản phẩm và lập tức gọi `find_element("test-BACK TO PRODUCTS")` không qua `WebDriverWait`, React Native chưa kịp hoàn tất render màn hình nên phát sinh `NoSuchElementException`. Khi dùng `WebDriverWait` + `EC.visibility_of_element_located`, 5/5 ca chạy ổn định hoàn toàn không cần `time.sleep`.
- **Điều hướng lịch sử (`3.6`) & cử chỉ cuộn (`mobile: scrollGesture` / `UiScrollable`):** Kết hợp `AppiumBy.ANDROID_UIAUTOMATOR` (`UiScrollable().scrollIntoView(...)`) để tìm sản phẩm nằm ngoài viewport `320×640` (`Sauce Labs Onesie`) và `execute_script("mobile: scrollGesture", ...)` để cuộn tới giá + nút `ADD TO CART` trong màn Chi tiết.

### 5.2. Kết quả thực thi (`tuan-07/test_chi_tiet_san_pham.py`)

| Mã TC | Tên ca kiểm thử | Loại | Điểm kiểm chứng cốt lõi | Trạng thái |
| :-: | :--- | :-: | :--- | :-: |
| TC01 | Mở chi tiết & đối chiếu tên, mô tả, giá | Tích cực | `click`, `ANDROID_UIAUTOMATOR`, `mobile: scrollGesture`, `text` khớp `PRODUCTS` | **PASSED** |
| TC02 | Cuộn tìm `Sauce Labs Onesie` & thêm vào giỏ | Tích cực | `UiScrollable().scrollIntoView`, giá `$7.99`, huy hiệu giỏ tăng lên `"1"` | **PASSED** |
| TC03 | Quay lại bằng `BACK TO PRODUCTS` & `driver.back()` | Tích cực | Cả nút UI và `driver.back()` đều đưa về `PRODUCTS` ổn định | **PASSED** |
| TC04 | Bắt `StaleElementReferenceException` sau `driver.back()` | Ngoại lệ | Màn Chi tiết bị React Navigation unmount → `.text` và `.is_displayed()` ném đúng `StaleElementReferenceException` | **PASSED** |
| TC05 | Tìm sản phẩm không tồn tại bằng `ANDROID_UIAUTOMATOR` | Tiêu cực | `WebDriverWait(driver, 2)` ném đúng `TimeoutException` | **PASSED** |

- **Kết quả chạy thật trên `Pixel_API_30`:** **5 / 5 PASSED trong `51.25s`**.
- **Minh chứng:** `tuan-07/anh/report.html`, `tuan-07/testcases.md`, `tuan-07/notes.md`.

![Tuần 7 - Chi tiết sản phẩm](tuan-07/anh/tc01_product_detail.png) ![Tuần 7 - Thêm vào giỏ từ chi tiết](tuan-07/anh/tc02_detail_add_to_cart.png)

---

## 6. Tuần 8 – API nâng cao, Chức năng 3: Màn DRAWING & Hộp thoại quyền + Báo cáo HTML

### 6.1. Nội dung lý thuyết & kỹ thuật nâng cao (`7.2`, `3.5`, `7.20`)
- **W3C Touch Actions (`7.2`):** Tạo nguồn cảm ứng `PointerInput(interaction.POINTER_TOUCH, "finger")` và xây chuỗi thao tác `ActionBuilder` (`move_to`, `pointer_down`, `move_to`, `pointer_up`, `perform`) vẽ nét chữ **Z** trên vùng vẽ `signature-pad`; so sánh trực tiếp với lệnh native `execute_script("mobile: dragGesture", ...)`.
- **Chụp ảnh phần tử (`7.20 WebElement`):** Dùng `canvas.screenshot(...)` và `canvas.screenshot_as_png` kết hợp điều kiện chờ tùy biến `WebDriverWait(driver, 8).until(lambda d: canvas.screenshot_as_png != before_png)` để xác thực thay đổi điểm ảnh trước/sau khi vẽ và xóa (`CLEAR`) mà không dùng `time.sleep`.
- **Hộp thoại hệ thống & ứng dụng (`3.5`):** Đặt `auto_grant_permissions = False` để kiểm thử thật cả luồng **từ chối quyền** (`alert.dismiss()`) lẫn **cấp quyền** (`alert.accept()`), xử lý đầy đủ chuỗi hộp thoại Android Rationale → System Permission → Save Success qua `driver.switch_to.alert`.

### 6.2. Kết quả thực thi (`tuan-08/test_ve_va_quyen.py` & báo cáo gộp `tuan-08/report.html`)

| Mã TC | Tên ca kiểm thử | Loại | Kết quả kiểm chứng | Trạng thái |
| :-: | :--- | :-: | :--- | :-: |
| TC01 | Vẽ chữ Z bằng `ActionBuilder` + `PointerInput(touch)` | Tích cực | `tc01_canvas_before.png != tc01_canvas_after.png` (chữ Z đỏ rõ nét) | **PASSED** |
| TC02 | Vẽ bằng `mobile: dragGesture` & xóa bằng `CLEAR` | Tích cực | Canvas đổi sau kéo vẽ và quay về nền trắng sau khi bấm `CLEAR` | **PASSED** |
| TC03 | Bấm `SAVE` & từ chối quyền lưu trữ (`dismiss()`) | Tiêu cực | Hộp thoại 1: `"Allow Swag Labs Mobile App..."` → Hộp thoại 2: `"Grant me permission to save the drawing"` | **PASSED** |
| TC04 | Bấm `SAVE`, cấp quyền (`accept()`) & xác nhận lưu | Tích cực | Xử lý tuần tự chuỗi Rationale → Allow → `"Save drawing: Drawing saved successfully to gallery"` | **PASSED** |
| TC05 | Bấm `SAVE` khi canvas trống | Biên | Không bật alert trong 2s (`TimeoutException`) & `switch_to.alert` ném `NoAlertPresentException` | **PASSED** |

- **Kết quả chạy riêng Tuần 8:** **5 / 5 PASSED trong `51.61s`** (`tuan-08/anh/report.html`).
- **Kết quả chạy gộp toàn bộ T6 + T7 + T8 bằng một lệnh duy nhất:**
  ```bash
  pytest -v tuan-06/test_sap_xep_san_pham.py tuan-07/test_chi_tiet_san_pham.py tuan-08/test_ve_va_quyen.py --html=tuan-08/report.html --self-contained-html
  ```
  → **16 / 16 PASSED trong `139.82s` (`02:19`)** (`tuan-08/report.html`).

![Tuần 8 - Vẽ chữ Z trên signature-pad](tuan-08/anh/tc01_canvas_after.png) ![Tuần 8 - Hộp thoại lưu thành công](tuan-08/anh/tc04_save_success_alert.png)

---

## 7. Tuần 9 – Chức năng 4: Màn giỏ hàng (YOUR CART)

### 7.1. Trọng tâm kỹ thuật (`5.1`, `7.20`, `4.3 By XPath`)
- Trên màn `YOUR CART`, các nhãn tên, mô tả, đơn giá và số lượng nằm bên trong các `ViewGroup` có `content-desc` (`test-Description`, `test-Price`, `test-Amount`). Kết hợp `By.XPATH` (`//android.view.ViewGroup[@content-desc='test-Description']/android.widget.TextView[1]`) với `find_elements` giúp trích xuất đồng loạt danh sách sản phẩm trong giỏ.
- Xử lý trường hợp giỏ hàng có nhiều món vượt chiều cao `640px` bằng cơ chế tự động cuộn `_scroll_to_cart_action` trong `test-Cart Content`.

### 7.2. Kết quả thực thi (`tuan-09/test_gio_hang.py`)

| Mã TC | Tên ca kiểm thử | Loại | Kết quả kiểm chứng | Trạng thái |
| :-: | :--- | :-: | :--- | :-: |
| TC01 | Kiểm tra giỏ hàng trống ban đầu | Biên | Tiêu đề `YOUR CART` hiển thị; `find_elements("test-Item")` = `0`; không có huy hiệu số | **PASSED** |
| TC02 | Thêm 2 sản phẩm & kiểm tra tên, số lượng, giá | Tích cực | Huy hiệu `"2"`; hiển thị đủ `Sauce Labs Backpack` (`$29.99`, QTY `1`) & `Sauce Labs Bike Light` (`$9.99`) | **PASSED** |
| TC03 | Xóa 1 sản phẩm & cập nhật huy hiệu | Tích cực | Bấm `REMOVE` xóa `Backpack` → huy hiệu giảm `"2"` → `"1"`, còn duy nhất `Bike Light` | **PASSED** |
| TC04 | `CONTINUE SHOPPING` giữ giỏ & điều hướng `CHECKOUT` | Tích cực | Về `PRODUCTS` vẫn giữ `"1"`; bấm `CHECKOUT` mở màn `CHECKOUT: INFORMATION` (`test-First Name`) | **PASSED** |
| TC05 | Xóa sản phẩm cuối cùng về giỏ rỗng | Biên | `test-Item` = `0`, `test-REMOVE` = `0`, huy hiệu giỏ biến mất hoàn toàn | **PASSED** |

- **Kết quả chạy thật trên `Pixel_API_30`:** **5 / 5 PASSED trong `36.09s`**.
- **Minh chứng:** `tuan-09/anh/report.html`, `tuan-09/testcases.md`, `tuan-09/notes.md`.

![Tuần 9 - 2 sản phẩm trong giỏ](tuan-09/anh/tc02_two_items_in_cart.png) ![Tuần 9 - Sau khi xóa còn 1 sản phẩm](tuan-09/anh/tc03_after_remove_one.png)

---

## 8. Tuần 10 – Chức năng 5: Xoay màn hình (Portrait / Landscape)

### 8.1. Trọng tâm kỹ thuật (`7.19`, `7.20`, `8.7 Screenshot`)
- Kiểm thử tương tác cấp thiết bị bằng `driver.orientation` (`PORTRAIT` / `LANDSCAPE`), đo kích thước cửa sổ bằng `driver.get_window_size()`, đo hình học phần tử bằng `element.size` và `element.location`, chụp ảnh đối chứng cả hai chiều bằng `driver.save_screenshot()`, đồng bộ kích thước sau xoay bằng `WebDriverWait`.
- Đảm bảo dọn dẹp môi trường tuyệt đối trong `tearDownClass`: luôn xoay trả thiết bị về `PORTRAIT` và khôi phục `adb shell wm set-fix-to-user-rotation disabled`.

### 8.2. Kết quả thực thi (`tuan-10/test_xoay_man_hinh.py`)

| Mã TC | Tên ca kiểm thử | Loại | Số liệu đo thực tế trên `Pixel_API_30` | Trạng thái |
| :-: | :--- | :-: | :--- | :-: |
| TC01 | Hình học `PRODUCTS` ở `PORTRAIT` | Tích cực | Cửa sổ `320×640`; `test-PRODUCTS` rộng `320px`; mọi phần tử nằm trong biên màn hình | **PASSED** |
| TC02 | Màn `PRODUCTS` ở `LANDSCAPE` (letterbox) | Tích cực | Cửa sổ hoán đổi `640×320`; `test-PRODUCTS` dịch vào khung letterbox (`x=240`, rộng `160px`) | **PASSED** |
| TC03 | Màn Chi tiết ở `LANDSCAPE` vs `PORTRAIT` | Tích cực | Nút `BACK TO PRODUCTS`: `LANDSCAPE` (`width=140px, x=250`) vs `PORTRAIT` (`width=300px, x=10`) | **PASSED** |
| TC04 | Xoay ngang giữa phiên `PRODUCTS` | Phát hiện lỗi | `MainActivity` bị Android tạo lại → mất phiên về `test-Login`, ô `Username` co còn `80px` (cắt chữ) | **PASSED** |
| TC05 | Khóa hướng dọc mặc định (`AndroidManifest`) | Tiêu cực | Khi `fix-to-user-rotation=disabled`, `driver.orientation = "LANDSCAPE"` ném `InvalidElementStateException` | **PASSED** |

- **Kết quả chạy thật trên `Pixel_API_30`:** **5 / 5 PASSED trong `50.74s`**.
- **Minh chứng:** `tuan-10/anh/report.html`, `tuan-10/testcases.md`, `tuan-10/notes.md`.

![Tuần 10 - PRODUCTS chiều ngang](tuan-10/anh/tc02_products_landscape.png) ![Tuần 10 - Mất phiên & cắt chữ khi xoay giữa phiên](tuan-10/anh/tc04_rotation_resets_to_login.png)

---

## 9. Tuần 11 – Tái cấu trúc toàn bộ theo Page Object Model (POM) & Kiểm chứng ổn định 3 lần

### 9.1. Kiến trúc Page Object Model (Selenium-Python `6.1` – `6.4`)

```mermaid
classDiagram
    class BasePageElement {
        +locator: Tuple
        +timeout: int
        +__set__(obj, value)
        +__get__(obj, owner)
    }
    class BasePage {
        +driver: WebDriver
        +timeout: int
        +wait(timeout)
        +find_visible(locator)
        +find_clickable(locator)
        +click(locator)
        +find_all(locator)
        +scroll_screen(direction, percent)
        +rotate_and_wait(target_orientation)
        +save_screenshot(output_dir, filename)
    }
    class LoginPage {
        +username_input: BasePageElement
        +password_input: BasePageElement
        +login(username, password)
        +get_error_message()
    }
    class ProductsPage {
        +select_sort_option(option_text)
        +get_visible_titles()
        +get_visible_prices()
        +open_first_product()
        +scroll_and_open_product(name)
        +add_first_available_to_cart()
        +open_cart()
        +open_drawing_via_menu()
    }
    class ProductDetailPage {
        +get_title_by_uiautomator(name)
        +get_price_after_scroll()
        +add_to_cart()
        +remove_from_cart()
        +back_to_products()
        +back_via_device_button()
    }
    class DrawingPage {
        +draw_z_with_action_builder()
        +draw_with_drag_gesture()
        +clear_canvas()
        +save_and_confirm_alerts()
    }
    class CartPage {
        +get_item_count()
        +get_visible_titles()
        +get_visible_prices()
        +remove_first_item()
        +continue_shopping()
        +proceed_to_checkout_and_cancel()
    }

    BasePage <|-- LoginPage
    BasePage <|-- ProductsPage
    BasePage <|-- ProductDetailPage
    BasePage <|-- DrawingPage
    BasePage <|-- CartPage
    LoginPage *-- BasePageElement
```

- **`tuan-11/locators.py` (6.4 Locators):** Tập trung toàn bộ bộ định vị của 6 màn hình (`LoginLocators`, `ProductsLocators`, `ProductDetailLocators`, `MenuLocators`, `DrawingLocators`, `CartLocators`). Khi UI đổi `content-desc` hay XPath chỉ cần sửa đúng 1 vị trí.
- **`tuan-11/pages/base_page.py` (6.2 & 6.3):** Lớp nền `BasePage` và Python descriptor `BasePageElement` (áp dụng trực tiếp trong `LoginPage` để gán `self.username_input = username`).
- **`tuan-11/conftest.py` (`pytest fixture`):** Cung cấp 3 fixture `app_driver`, `logged_in_driver`, `rotation_driver` ở `scope="module"`, tách biệt hoàn toàn vòng đời phiên Appium khỏi kịch bản kiểm thử.

### 9.2. Kết quả kiểm chứng chạy ổn định 3 lần liên tiếp (54 / 54 lượt PASSED)

Lệnh chạy:
```bash
pytest -v tuan-11/tests --html=tuan-11/anh/report_run<N>.html --self-contained-html
```

| Lần chạy | Số ca kiểm thử | PASSED | FAILED | Thời gian chạy | Tỷ lệ đạt | Báo cáo HTML |
| :-: | :-: | :-: | :-: | :-: | :-: | :--- |
| **Lần 1** | 18 | 18 | 0 | `124.01s` (`02:04`) | **100%** | `tuan-11/anh/report_run1.html` |
| **Lần 2** | 18 | 18 | 0 | `125.26s` (`02:05`) | **100%** | `tuan-11/anh/report_run2.html` |
| **Lần 3** | 18 | 18 | 0 | `123.40s` (`02:03`) | **100%** | `tuan-11/anh/report_run3.html` |
| **Tổng** | **54 lượt** | **54** | **0** | **TB `124.22s` (±1.0s)** | **100%** | `tuan-11/report.html` & `tuan-11/run_log.md` |

Phân bổ 18 ca kiểm thử POM:
- `test_01_login.py` (3 ca): bỏ trống mật khẩu (`Password is required`), `locked_out_user` (tài khoản bị khóa), `standard_user` (đăng nhập thành công).
- `test_02_sort.py` (3 ca): sắp xếp A–Z/Z–A, sắp xếp giá tăng/giảm, ngoại lệ `TimeoutException`.
- `test_03_product_detail.py` (3 ca): đối chiếu chi tiết + `scrollGesture`, `UiScrollable` tìm `Onesie` + thêm/xóa giỏ, `driver.back()` + `StaleElementReferenceException`.
- `test_04_drawing.py` (3 ca): vẽ chữ Z bằng `ActionBuilder`/`PointerInput` + `element.screenshot()`, `mobile: dragGesture` + `CLEAR`, `SAVE` alerts + canvas trống không bật alert.
- `test_05_cart.py` (3 ca): giỏ trống ban đầu, thêm 2 món đối chiếu XPath, xóa từng món + `CHECKOUT` + làm rỗng giỏ.
- `test_06_orientation.py` (3 ca): hình học `PRODUCTS` dọc/ngang, đối chiếu màn Chi tiết hai chiều xoay, khóa hướng Manifest (`InvalidElementStateException`).

---

## 10. Tổng hợp lỗi thực tế & phát hiện kỹ thuật trên Swag Labs v2.7.1

Nhờ thực thi **100% trên ứng dụng thật** (không dùng Mock), bộ kiểm thử tự động của Team A1 đã phát hiện các lỗi và đặc thù hành vi thực tế có giá trị kiểm thử cao:

| Mã | Màn hình / Tuần | Loại | Mô tả hiện tượng & nguyên nhân kỹ thuật | Bằng chứng |
| :-: | :--- | :---: | :--- | :--- |
| **BUG-01** | `PRODUCTS` → `LANDSCAPE` (T10) | **Lỗi chức năng (High)** | Khi xoay màn hình từ `PORTRAIT` sang `LANDSCAPE` giữa phiên làm việc, Android tạo lại (`recreate`) `MainActivity` khiến trạng thái React Navigation bị xóa hoàn toàn và người dùng bị đăng xuất về màn `test-Login`. | `tuan-10/anh/tc04_rotation_resets_to_login.png` |
| **BUG-02** | `Login` / `PRODUCTS` / Chi tiết ở `LANDSCAPE` (T10) | **Lỗi giao diện (Medium)** | Do `MainActivity` khóa cứng `SCREEN_ORIENTATION_PORTRAIT`, khi hệ thống ép xoay ngang `640×320`, Android thu hẹp ứng dụng vào khung letterbox `160×296` (`x=240`), khiến ô `Username` co từ `240px` xuống `80px` làm cắt chữ `"Username"` → `"Usernam"`. | `tuan-10/anh/tc02_products_landscape.png`, `tc04_rotation_resets_to_login.png` |
| **OBS-01** | `Menu → DRAWING` (T8) | **Đặc thù WebView** | Phần tử `signature-pad` nằm trong Android WebView với `resource-id="signature-pad"` không có tiền tố package; dùng `AppiumBy.ID` bị UiAutomator2 ghép `com.swaglabsmobileapp:id/` gây `NoSuchElementError`. Khắc phục bằng XPath `@resource-id='signature-pad'`. | `tuan-08/test_ve_va_quyen.py` |
| **OBS-02** | `Menu → DRAWING` (T8) | **Hành vi Android Permission** | Sau 1 lần từ chối quyền lưu trữ (`Deny`), lần bấm `SAVE` tiếp theo Android kích hoạt cờ `shouldShowRequestPermissionRationale`, phát sinh chuỗi 3 hộp thoại liên tiếp (Rationale → System Permission → Save Success). | `tuan-08/anh/tc03_permission_deny.png`, `tc04_save_success_alert.png` |
| **OBS-03** | `PRODUCTS` ↔ Chi tiết (T7) | **Đặc thù React Navigation** | Đẩy màn Chi tiết lên trên (`PRODUCTS → Detail`) vẫn giữ `PRODUCTS` trong stack, chỉ khi `driver.back()` pop màn Chi tiết thì cây phần tử màn Chi tiết mới bị unmount hoàn toàn và ném `StaleElementReferenceException`. | `tuan-07/anh/tc04_stale_element_exception.png` |

---

## 11. Ma trận truy vết 100% API bắt buộc theo phân công Team A1

Đối chiếu trực tiếp với [Phan_cong_GitHub_T6-T11_v3.xlsx](../Phan_cong_GitHub_T6-T11_v3.xlsx):

| Tuần | Mục tài liệu Selenium-Python | Hàm / Thành phần bắt buộc | Vị trí triển khai thực tế trong kho mã | Trạng thái |
| :-: | :--- | :--- | :--- | :-: |
| **T6** | `5.1`, `5.2`, `7.5`, `7.1` | `webdriver.Remote`, `AppiumBy.ACCESSIBILITY_ID`, `WebDriverWait`, `EC.visibility_of_element_located`, `EC.element_to_be_clickable`, `implicitly_wait`, `find_elements`, `TimeoutException` | `tuan-06/test_sap_xep_san_pham.py`, `tuan-11/tests/test_02_sort.py` | **Đạt 8/8** |
| **T7** | `3.6`, `5.1`, `7.19`, `7.1` | `click`, `text`, `back`, `WebDriverWait`, `mobile: scrollGesture`, `AppiumBy.ANDROID_UIAUTOMATOR`, `StaleElementReferenceException` | `tuan-07/test_chi_tiet_san_pham.py`, `tuan-11/pages/product_detail_page.py`, `tuan-11/tests/test_03_product_detail.py` | **Đạt 7/7** |
| **T8** | `7.2`, `3.5`, `7.20` | `ActionBuilder`, `PointerInput (touch)`, `pointer_down`, `move_to`, `pointer_up`, `execute_script (mobile: dragGesture)`, `switch_to.alert`, `screenshot (element)` | `tuan-08/test_ve_va_quyen.py`, `tuan-11/pages/drawing_page.py`, `tuan-11/tests/test_04_drawing.py` | **Đạt 8/8** |
| **T9** | `5.1`, `7.20`, `4.3` | `AppiumBy.ACCESSIBILITY_ID`, `find_elements`, `text`, `click`, `WebDriverWait`, `EC.visibility_of_element_located` *(+ `By.XPATH`)* | `tuan-09/test_gio_hang.py`, `tuan-11/pages/cart_page.py`, `tuan-11/tests/test_05_cart.py` | **Đạt 6/6** |
| **T10** | `7.19`, `7.20`, `8.7` | `orientation`, `get_window_size`, `size`, `location`, `save_screenshot`, `WebDriverWait` | `tuan-10/test_xoay_man_hinh.py`, `tuan-11/pages/base_page.py`, `tuan-11/tests/test_06_orientation.py` | **Đạt 6/6** |
| **T11** | `6.1`, `6.2`, `6.3`, `6.4` | `locators.py`, `BasePage`, `LoginPage`, `<Trang>Page`, `WebDriverWait`, `pytest fixture`, `pytest --html` | `tuan-11/locators.py`, `tuan-11/pages/*`, `tuan-11/conftest.py`, `tuan-11/tests/*`, `tuan-11/report.html` | **Đạt 7/7** |

---

## 12. Quy trình làm việc nhóm trên GitHub (T6 – T11)

Kho mã `https://github.com/Nanhhhhhhh/kttd-a1` tuân thủ nghiêm ngặt tài liệu `Huong_dan_GitHub_lam_viec_nhom.pdf`:
- **Bảo vệ nhánh `main`:** Không đẩy trực tiếp vào `main`; mọi thay đổi đều đi qua nhánh con `tXX-<việc>` → Pull Request vào nhánh tuần `week-XX` → Pull Request từ `week-XX` vào `main`.
- **Giữ nguyên các nhánh tuần (`week-06`, `week-07`, `week-08`, `week-09`, `week-10`, `week-11`)** sau khi gộp để giảng viên kiểm tra lịch sử từng tuần.
- **Quản trị Issues, Labels & Milestones:** Đủ 10 nhãn (`tuan-06`..`tuan-11`, `code`, `tai-lieu`, `slide`, `loi`), **6 Milestones** tương ứng T6–T11 đều hoàn thành và đã đóng.

| Tuần | Milestone | Nhánh tuần (giữ lại) | Issues đã đóng | PR nhánh con → `week-XX` | PR `week-XX` → `main` |
| :-: | :--- | :--- | :--- | :--- | :-: |
| **T6** | Milestone #1 – Sắp xếp sản phẩm *(closed)* | `week-06` | `#1`, `#2`, `#3`, `#4`, `#10` | `#5`, `#6`, `#7`, `#8`, `#11` | `#9`, `#12` |
| **T7** | Milestone #2 – Chi tiết sản phẩm & quay lại *(closed)* | `week-07` | `#13`, `#14`, `#15`, `#16` | `#17`, `#18`, `#19`, `#20` | `#21` |
| **T8** | Milestone #3 – Màn DRAWING & Báo cáo HTML *(closed)* | `week-08` | `#22`, `#23`, `#24`, `#25` | `#26`, `#27`, `#28`, `#29` | `#30` |
| **T9** | Milestone #4 – Màn giỏ hàng YOUR CART *(closed)* | `week-09` | `#31`, `#32`, `#33`, `#34` | `#35`, `#36`, `#37`, `#38` | `#39` |
| **T10** | Milestone #5 – Xoay màn hình Portrait/Landscape *(closed)* | `week-10` | `#40`, `#41`, `#42`, `#43` | `#44`, `#45`, `#46`, `#47` | `#48` |
| **T11** | Milestone #6 – Page Object Model & Ổn định 3 lần *(closed)* | `week-11` | `#49`, `#50`, `#51`, `#52` | `#53`, `#54`, `#55`, `#56` | `#57` *(+ PR báo cáo cuối)* |

---

## 13. Bài học kinh nghiệm, đánh giá sử dụng AI & hướng phát triển

### 13.1. Bài học kinh nghiệm cốt lõi
1. **Không bao giờ tin tưởng Mock trong kiểm thử UI:** Khi chuyển từ bản có `MockAppiumDriver` ở Tuần 6 sang chạy 100% trên máy ảo Android thật, nhóm phát hiện hàng loạt vấn đề thực tế mà Mock không bao giờ thấy được (`signature-pad` không có tiền tố package, chuỗi 3 hộp thoại Android Rationale, màn `PRODUCTS` không unmount khi push, và lỗi mất phiên khi xoay màn hình ở Swag Labs v2.7.1).
2. **Loại bỏ hoàn toàn `time.sleep`:** Dùng `WebDriverWait` với `expected_conditions` và điều kiện chờ tùy biến (như chờ dữ liệu PNG canvas thay đổi, chờ kích thước cửa sổ hoán đổi) giúp bộ 18 ca POM chạy ổn định 3/3 lần với độ lệch thời gian dưới 2 giây.
3. **Sức mạnh của Page Object Model (Tuần 11):** Khi tách riêng `locators.py`, `BasePage`, các `<Trang>Page` và `conftest.py`, độ dài mỗi tệp test giảm còn 30–85 dòng, dễ đọc như đặc tả nghiệp vụ và giảm mạnh công sức bảo trì.

### 13.2. Cách nhóm sử dụng AI có kiểm soát
- Nhóm chỉ dùng AI để tra cứu cú pháp W3C Actions (`ActionBuilder`/`PointerInput`), tìm hiểu cơ chế `UiAutomator2` (`scrollGesture`, `wm set-fix-to-user-rotation`), và gợi ý cấu trúc descriptor `BasePageElement`.
- Mọi đề xuất của AI đều được **kiểm chứng trực tiếp trên máy ảo `Pixel_API_30`**: các giả định sai (như `AppiumBy.ID` cho `signature-pad` hay giả định `PRODUCTS` bị stale khi mở màn Chi tiết) đều được nhóm phát hiện qua log chạy thật, phân tích nguyên nhân gốc và tự sửa lại cho đúng bản chất ứng dụng.

### 13.3. Hướng phát triển tiếp theo
- Tích hợp **GitHub Actions** chạy bộ kiểm thử POM tự động trên Android Emulator khi mở Pull Request.
- Mở rộng chạy song song trên nhiều máy ảo khác độ phân giải / API level (ví dụ API 30 và API 34) bằng `pytest-xdist`.
- Bổ sung kiểm thử luồng thanh toán đầu-cuối (End-to-End Checkout Overview & Complete) trên cùng kiến trúc POM `tuan-11/`.
