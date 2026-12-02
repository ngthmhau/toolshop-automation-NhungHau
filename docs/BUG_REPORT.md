# Báo cáo lỗi Toolshop BUGGY

Bằng chứng từ artifact `report-buggy` của CI trên nhánh `feature/hau-sprint-final`. Bộ test tương ứng đã xanh trên PROD ở Sprint 2b. Nhóm cần tái hiện các bước bằng tay trước khi nghiệm thu.

| Mã | Chức năng | Lỗi | Test phát hiện |
|---|---|---|---|
| BUG-001 | Đăng nhập | Biểu mẫu rỗng hiện lỗi sai | `test_login_empty_form_shows_required_errors` |
| BUG-002 | Tìm kiếm | Không hiện thông báo khi không có kết quả | `test_search_keyword_without_results` |
| BUG-003 | API tìm kiếm | Tìm `wrench` trả sản phẩm không khớp | `test_search_api_returns_only_matching_names[wrench]` |
| BUG-004 | Giỏ hàng | Thành tiền dòng bằng 0 khi số lượng là 2 | `test_cart_line_price_equals_unit_price_times_quantity` |

## BUG-001 — Biểu mẫu đăng nhập rỗng báo sai

- Chức năng: Đăng nhập, kiểm tra dữ liệu bắt buộc.
- Môi trường: Toolshop BUGGY, Chromium trên GitHub Actions.
- Bước tái hiện:
  1. Mở trang Sign in.
  2. Để trống Email và Password.
  3. Bấm Login.
- Mong đợi: `Email is required` và `Password is required`.
- Thực tế: `Invalid email or password`; test không tìm thấy `Email is required`.
- Test: `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors`.
- Bằng chứng: [BUG-001.png](screenshots/BUG-001.png), trace trong artifact `report-buggy`.

## BUG-002 — Tìm kiếm rỗng không hiện thông báo

- Chức năng: Tìm kiếm sản phẩm.
- Môi trường: Toolshop BUGGY, Chromium trên GitHub Actions.
- Bước tái hiện:
  1. Mở trang chủ.
  2. Tìm `zzznothing999`.
  3. Quan sát vùng kết quả.
- Mong đợi: Hiện thông báo không có sản phẩm phù hợp.
- Thực tế: Thông báo `no-results` không xuất hiện. Cả hai trường hợp BDD với `zzznothing999` và `no-such-tool-842` đều đỏ.
- Test: `tests/ui/test_search.py::test_search_keyword_without_results`, `tests/bdd/test_search_bdd.py`.
- Bằng chứng: [BUG-002.png](screenshots/BUG-002.png), trace của BDD trong artifact `report-buggy`.

## BUG-003 — API tìm kiếm trả sản phẩm không khớp

- Chức năng: API tìm kiếm sản phẩm.
- Môi trường: Toolshop BUGGY, API cục bộ `http://localhost:8091` trên GitHub Actions.
- Bước tái hiện:
  1. Gửi GET `/products/search?q=wrench`.
  2. Đọc trường `name` trong `data`.
- Mong đợi: Mọi tên đều chứa `wrench`, không phân biệt chữ hoa chữ thường.
- Thực tế: Kết quả gồm `Adjustable Wrench`, `Angled Spanner`, `Phillips Screwdriver`, `Circular Saw`. Ba tên sau không chứa `wrench`.
- Test: `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]`.
- Bằng chứng: assertion và trace API trong artifact `report-buggy`.

## BUG-004 — Thành tiền dòng giỏ hàng bằng 0

- Chức năng: Tính tiền giỏ hàng.
- Môi trường: Toolshop BUGGY, Chromium trên GitHub Actions.
- Bước tái hiện:
  1. Mở Combination Pliers.
  2. Thêm số lượng 2 vào giỏ.
  3. Mở giỏ và so sánh đơn giá, thành tiền dòng, tổng tiền.
- Mong đợi: `$14.15 × 2 = $28.30`.
- Thực tế: Thành tiền dòng `$00.00`, tổng giỏ `$28.30`. Assertion nhận `[0.0]` thay vì `[28.3]`.
- Test: `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity`.
- Bằng chứng: [BUG-004.png](screenshots/BUG-004.png), trace trong artifact `report-buggy`.

## Không tính

- Test mô phỏng danh sách sản phẩm rỗng có cùng triệu chứng với BUG-002.
- `POST /carts` trả 404. Cần xác nhận endpoint có được bản BUGGY hỗ trợ.
- Test menu tài khoản dừng ở trang Login. Cần kiểm tra lưu phiên và đăng nhập.
- Test Continue Shopping timeout khi chọn sản phẩm. Cần tái hiện riêng.
