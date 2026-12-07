# KTTD – Team A1: Kiểm thử tự động ứng dụng Android Swag Labs (Tuần 6 – Tuần 11)

**Học phần:** Kiểm thử phần mềm – Thực hành kiểm thử tự động (`INT1401`)  
**Nhóm:** Team **A1** (App Testing Team 1 / Nhóm N01)  
**Ứng dụng kiểm thử:** Swag Labs Mobile App Android (`com.swaglabsmobileapp`, APK `v2.7.1`)  
**Tài khoản kiểm thử:** `standard_user` / `secret_sauce` · `locked_out_user` / `secret_sauce`  
**Kho mã nguồn GitHub:** https://github.com/Nanhhhhhhh/kttd-a1  

---

## 👥 Danh sách thành viên Nhóm A1

1. **Đoàn Nam Anh (`A46489`)** – Nhóm trưởng
2. **Nguyễn Bá Tùng Bách (`A45575`)** – Thành viên
3. **Đoàn Ngọc Huy (`A46445`)** – Thành viên
4. **Phạm Hùng (`A43714`)** – Thành viên
5. **Đặng Hoàng Nam (`A45514`)** – Thành viên

---

## 📊 Tổng hợp nội dung & kết quả thực thi (100% chạy thật trên Emulator `Pixel_API_30` + Appium `3.9.0`)

| Tuần | Nhánh | Chức năng kiểm thử | Kết quả thật | Báo cáo HTML |
| :-: | :--- | :--- | :-: | :--- |
| **Tuần 6** | `week-06` | Sắp xếp sản phẩm (`PRODUCTS`) & Waits/Locators/Exceptions | **6 / 6 PASSED** (`29.63s`) | `tuan-06/anh/report.html` |
| **Tuần 7** | `week-07` | Chi tiết sản phẩm & quay lại (`scrollGesture`, `ANDROID_UIAUTOMATOR`, `back`, `StaleElement`) | **5 / 5 PASSED** (`51.25s`) | `tuan-07/anh/report.html` |
| **Tuần 8** | `week-08` | Màn `DRAWING` & hộp thoại quyền (`ActionBuilder`, `dragGesture`, `switch_to.alert`, `element.screenshot`) + Báo cáo tổng T6–T8 | **5 / 5 PASSED** (`51.61s`) · **16/16 gộp** (`139.82s`) | `tuan-08/report.html` |
| **Tuần 9** | `week-09` | Màn giỏ hàng (`YOUR CART`) | **5 / 5 PASSED** (`36.09s`) | `tuan-09/anh/report.html` |
| **Tuần 10** | `week-10` | Xoay màn hình (`Portrait / Landscape`) trên `PRODUCTS` & Chi tiết | **5 / 5 PASSED** (`50.74s`) | `tuan-10/anh/report.html` |
| **Tuần 11** | `week-11` | **Page Object Model (POM)** cho Đăng nhập + 5 chức năng (T6–T10), chạy ổn định **3 lần liên tiếp** | **18 / 18 PASSED × 3** (`54/54 lượt`, TB `124.22s`) | `tuan-11/report.html` & `tuan-11/run_log.md` |

- 📄 **Báo cáo tổng hợp lớn (Tuần 6 – Tuần 11):** [`bao_cao_cuoi.md`](bao_cao_cuoi.md)
- 📝 **Tổng kết nhóm cuối đợt:** [`tong_ket.md`](tong_ket.md)

---

## 🛠️ Hướng dẫn cài đặt & lệnh chạy kiểm thử

1. **Cài đặt thư viện Python:**
   ```bash
   pip install -r requirements.txt
   ```
2. **Khởi động máy ảo Android (`Pixel_API_30`), cài APK (nếu chưa có) và chạy Appium Server:**
   ```bash
   emulator -avd Pixel_API_30 &
   adb install -r apps/SauceLabs_Sample_App.apk
   appium --address 127.0.0.1 --port 4723
   ```
3. **Chạy kiểm thử theo từng tuần:**
   ```bash
   pytest -v tuan-06/test_sap_xep_san_pham.py --html=tuan-06/anh/report.html --self-contained-html
   pytest -v tuan-07/test_chi_tiet_san_pham.py --html=tuan-07/anh/report.html --self-contained-html
   pytest -v tuan-08/test_ve_va_quyen.py --html=tuan-08/anh/report.html --self-contained-html
   pytest -v tuan-09/test_gio_hang.py --html=tuan-09/anh/report.html --self-contained-html
   pytest -v tuan-10/test_xoay_man_hinh.py --html=tuan-10/anh/report.html --self-contained-html
   ```
4. **Chạy toàn bộ bộ kiểm thử Page Object Model (Tuần 11 – Đăng nhập + 5 chức năng):**
   ```bash
   pytest -v tuan-11/tests --html=tuan-11/report.html --self-contained-html
   ```

---

## 📁 Cấu trúc thư mục kho mã nguồn

```text
kttd-a1/
├── README.md
├── bao_cao_cuoi.md             # Báo cáo tổng hợp lớn từ Tuần 6 đến Tuần 11
├── tong_ket.md                 # Tổng kết 3 điều học được, 1 điều khó, 1 hướng mở rộng
├── requirements.txt
├── .gitignore
├── .github/pull_request_template.md
├── apps/SauceLabs_Sample_App.apk
├── tuan-06/                    # Sắp xếp sản phẩm (testcases.md, test_sap_xep_san_pham.py, notes.md, anh/)
├── tuan-07/                    # Chi tiết sản phẩm & quay lại (testcases.md, test_chi_tiet_san_pham.py, notes.md, anh/)
├── tuan-08/                    # Màn DRAWING & quyền + report.html tổng T6–T8
├── tuan-09/                    # Màn giỏ hàng YOUR CART (testcases.md, test_gio_hang.py, notes.md, anh/)
├── tuan-10/                    # Xoay màn hình Portrait / Landscape (testcases.md, test_xoay_man_hinh.py, notes.md, anh/)
└── tuan-11/                    # Page Object Model (conftest.py, locators.py, pages/, tests/, run_log.md, notes.md, report.html, anh/)
```
