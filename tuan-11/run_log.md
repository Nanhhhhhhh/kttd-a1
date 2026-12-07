# Nhật ký Chạy Ổn định 3 Lần Liên tiếp – Bộ Kiểm thử Page Object Model (Tuần 11 – Team A1)

- **Lệnh thực thi:** `pytest -v tuan-11/tests --html=tuan-11/anh/report_run<N>.html --self-contained-html`
- **Môi trường:** macOS 15.7.7 (ARM64) · Python 3.13.9 · pytest 8.4.2 · pytest-html 4.2.0 · Appium 3.9.0 (`uiautomator2@8.7.2`) · Android Emulator `Pixel_API_30` · Swag Labs APK `v2.7.1`
- **Tiêu chí:** Chạy thật 100% trên máy ảo Android, **không dùng Mock**, **không dùng `time.sleep`**.

## 1. Bảng tổng hợp kết quả 3 lần chạy liên tiếp

| Lần chạy | Số ca kiểm thử | PASSED | FAILED | Thời gian chạy | Tỷ lệ đạt | Tệp báo cáo HTML |
| :---: | :---: | :---: | :---: | :---: | :---: | :--- |
| **Lần 1** | 18 | 18 | 0 | 124.01s (02:04) | **100%** | `tuan-11/anh/report_run1.html` |
| **Lần 2** | 18 | 18 | 0 | 125.26s (02:05) | **100%** | `tuan-11/anh/report_run2.html` |
| **Lần 3** | 18 | 18 | 0 | 123.40s (02:03) | **100%** | `tuan-11/anh/report_run3.html` |
| **Tổng cộng** | **54 lượt** | **54** | **0** | **TB: 124.22s/lần** | **100%** | `tuan-11/report.html` |

## 2. Phân bổ 18 ca kiểm thử theo 6 nhóm chức năng

| Tệp kiểm thử | Chức năng tương ứng | Số ca | Lần 1 | Lần 2 | Lần 3 |
| :--- | :--- | :---: | :---: | :---: | :---: |
| `tests/test_01_login.py` | Đăng nhập (`LoginPage`) | 3 | 3/3 PASSED | 3/3 PASSED | 3/3 PASSED |
| `tests/test_02_sort.py` | Chức năng 1 – Sắp xếp sản phẩm (T6) | 3 | 3/3 PASSED | 3/3 PASSED | 3/3 PASSED |
| `tests/test_03_product_detail.py` | Chức năng 2 – Chi tiết sản phẩm & quay lại (T7) | 3 | 3/3 PASSED | 3/3 PASSED | 3/3 PASSED |
| `tests/test_04_drawing.py` | Chức năng 3 – Màn DRAWING & hộp thoại quyền (T8) | 3 | 3/3 PASSED | 3/3 PASSED | 3/3 PASSED |
| `tests/test_05_cart.py` | Chức năng 4 – Màn giỏ hàng `YOUR CART` (T9) | 3 | 3/3 PASSED | 3/3 PASSED | 3/3 PASSED |
| `tests/test_06_orientation.py` | Chức năng 5 – Xoay màn hình `Portrait / Landscape` (T10) | 3 | 3/3 PASSED | 3/3 PASSED | 3/3 PASSED |

## 3. Nhận xét về độ ổn định
- Cả **3 lần chạy liên tiếp đều đạt 18/18 PASSED (54/54 lượt)**, độ lệch thời gian giữa 3 lần dưới **1.9 giây** (`123.40s` – `125.26s`).
- Không phát sinh ca lỗi ngẫu nhiên (*flaky test*) nhờ thiết kế mỗi module dùng fixture sạch (`no_reset=False`), chờ tường minh hoàn toàn bằng `WebDriverWait` và luôn khôi phục hướng màn hình `PORTRAIT` trong khối `finally` của `rotation_driver`.
