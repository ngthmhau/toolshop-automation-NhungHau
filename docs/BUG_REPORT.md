# Báo cáo lỗi Toolshop BUGGY

Bằng chứng từ artifact `report-buggy` của CI trên nhánh `feature/hau-sprint-final`. Bộ test tương ứng đã xanh trên PROD ở Sprint 2b. Nhóm cần tái hiện các bước bằng tay trước khi nghiệm thu.

| Mã | Chức năng | Lỗi | Test phát hiện |
|---|---|---|---|
| BUG-001 | Đăng nhập | Biểu mẫu rỗng hiện lỗi sai | `test_login_empty_form_shows_required_errors` |
| BUG-002 | Tìm kiếm | Không hiện thông báo khi không có kết quả | `test_search_keyword_without_results` |
| BUG-003 | API tìm kiếm | Tìm `wrench` trả sản phẩm không khớp | `test_search_api_returns_only_matching_names[wrench]` |
| BUG-004 | Giỏ hàng | Thành tiền dòng bằng 0 khi số lượng là 2 | `test_cart_line_price_equals_unit_price_times_quantity` |
| BUG-005 | Đăng ký | API trả về trường `password` trong response | `test_register_response_does_not_expose_password` |
| BUG-006 | Điều hướng | Menu hiển thị sai `Contakt` thay vì `Contact` | `test_header_labels_are_spelled_correctly` |
| BUG-007 | Bộ lọc giá | Sản phẩm có giá vượt quá mức tối đa vẫn xuất hiện | `test_price_slider_max_20_shows_only_products_up_to_20` |

## BUG-001 — Biểu mẫu đăng nhập rỗng báo sai

- **Chức năng:** Đăng nhập, kiểm tra dữ liệu bắt buộc.
- **Môi trường:** Toolshop BUGGY, Chromium trên GitHub Actions (Test PASS trên PROD).
- **Các bước tái hiện:**
  1. Mở trang Sign in.
  2. Để trống cả Email và Password.
  3. Nhấn nút Login.
- **Kết quả mong đợi:** Hiển thị thông báo `Email is required` và `Password is required`.
- **Kết quả thực tế:** Hệ thống hiển thị `Invalid email or password` thay vì thông báo yêu cầu nhập Email và Password. Test không tìm thấy thông báo `Email is required`.
- **Test phát hiện:** `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors`.
- **Bằng chứng:** [BUG-001.png](screenshots/BUG-001.png), trace trong artifact `report-buggy`.
- **Ghi chú:** Test PASS trên PROD và FAIL trên BUGGY. Assertion xác nhận thông báo lỗi không đúng với trường hợp biểu mẫu để trống.

## BUG-002 — Tìm kiếm không có kết quả nhưng không hiển thị thông báo

- **Chức năng:** Tìm kiếm sản phẩm.
- **Môi trường:** Toolshop BUGGY, Chromium trên GitHub Actions (Test PASS trên PROD).
- **Các bước tái hiện:**
  1. Mở trang chủ Toolshop.
  2. Nhập từ khóa `zzznothing999` vào ô tìm kiếm.
  3. Thực hiện tìm kiếm và quan sát vùng hiển thị kết quả.
- **Kết quả mong đợi:** Hiển thị thông báo cho biết không tìm thấy sản phẩm phù hợp với từ khóa.
- **Kết quả thực tế:** Không có sản phẩm phù hợp nhưng thông báo `no-results` không xuất hiện. Hai trường hợp BDD với từ khóa `zzznothing999` và `no-such-tool-842` cũng gặp lỗi tương tự.
- **Test phát hiện:** `tests/ui/test_search.py::test_search_keyword_without_results`, `tests/bdd/test_search_bdd.py`.
- **Bằng chứng:** [BUG-002.png](screenshots/BUG-002.png), trace của BDD trong artifact `report-buggy`.
- **Ghi chú:** Các test tìm kiếm không có kết quả cùng thất bại do một nguyên nhân nên chỉ tính là một lỗi.

## BUG-003 — API tìm kiếm trả về sản phẩm không khớp từ khóa

- **Chức năng:** API tìm kiếm sản phẩm.
- **Môi trường:** Toolshop BUGGY, API chạy trên GitHub Actions tại `http://localhost:8091` (Test PASS trên PROD).
- **Các bước tái hiện:**
  1. Gửi request GET đến endpoint `/products/search?q=wrench`.
  2. Nhận response từ API.
  3. Kiểm tra trường `name` của các sản phẩm trong mảng `data`.
- **Kết quả mong đợi:** Tất cả tên sản phẩm trả về phải chứa từ khóa `wrench`, không phân biệt chữ hoa và chữ thường.
- **Kết quả thực tế:** API trả về các sản phẩm gồm `Adjustable Wrench`, `Angled Spanner`, `Phillips Screwdriver` và `Circular Saw`. Trong đó, ba sản phẩm sau không chứa từ khóa `wrench`.
- **Test phát hiện:** `tests/api/test_products_api.py::test_search_api_returns_only_matching_names[wrench]`.
- **Bằng chứng:** [BUG-003.png](screenshots/BUG-003.png), assertion và trace API trong artifact `report-buggy`.
- **Ghi chú:** Test kiểm tra điều kiện tất cả tên sản phẩm phải khớp từ khóa. Kết quả trên BUGGY vi phạm điều kiện này.

## BUG-004 — Thành tiền sản phẩm trong giỏ hàng bằng 0

- **Chức năng:** Giỏ hàng, tính thành tiền sản phẩm.
- **Môi trường:** Toolshop BUGGY, Chromium trên GitHub Actions (Test PASS trên PROD).
- **Các bước tái hiện:**
  1. Mở trang chi tiết sản phẩm Combination Pliers.
  2. Chọn số lượng là 2 và thêm sản phẩm vào giỏ hàng.
  3. Mở giỏ hàng và kiểm tra đơn giá, thành tiền dòng và tổng tiền.
- **Kết quả mong đợi:** Thành tiền dòng phải bằng đơn giá nhân với số lượng: `$14.15 × 2 = $28.30`.
- **Kết quả thực tế:** Thành tiền dòng hiển thị `$00.00`, trong khi tổng tiền giỏ hàng là `$28.30`. Assertion nhận được giá trị `[0.0]` thay vì `[28.3]`.
- **Test phát hiện:** `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity`.
- **Bằng chứng:** [BUG-004.png](screenshots/BUG-004.png), trace trong artifact `report-buggy`.
- **Ghi chú:** Lỗi nằm ở giá trị thành tiền của từng dòng sản phẩm. Các kịch bản BDD gặp cùng nguyên nhân chỉ được tính là một lỗi.

## BUG-005 — API đăng ký trả về trường password trong response

- **Chức năng:** API đăng ký tài khoản.
- **Môi trường:** Toolshop BUGGY – `https://api-with-bugs.practicesoftwaretesting.com` (Test PASS trên PROD – `https://api.practicesoftwaretesting.com`).
- **Các bước tái hiện:**
  1. Gửi request đăng ký một tài khoản mới bằng API.
  2. Nhận response từ API.
  3. Kiểm tra nội dung JSON response để xác định có trường `password` hay không.
- **Kết quả mong đợi:** API trả về HTTP 201 và JSON response không được chứa trường `password`.
- **Kết quả thực tế:** API trả về HTTP 201 nhưng JSON response vẫn chứa trường `password`. Giá trị của trường này là một chuỗi hash.
- **Test phát hiện:** `tests/api/test_users_api.py::test_register_response_does_not_expose_password`.
- **Bằng chứng:** [BUG-005.png](screenshots/BUG-005.png), assertion trong báo cáo và trace API trong artifact `report-buggy`.
- **Ghi chú:** Test PASS trên PROD (`1 passed`) và FAIL trên BUGGY. Cần che giá trị hash trong ảnh bằng chứng để tránh tiết lộ dữ liệu nhạy cảm.

## BUG-006 — Menu điều hướng hiển thị sai chính tả

- **Chức năng:** Điều hướng / Header.
- **Môi trường:** Toolshop BUGGY – `https://with-bugs.practicesoftwaretesting.com` (Test PASS trên PROD).
- **Các bước tái hiện:**
  1. Mở trang chủ Toolshop.
  2. Quan sát menu điều hướng ở phần Header.
  3. Kiểm tra nhãn menu Contact.
- **Kết quả mong đợi:** Nhãn menu phải hiển thị chính xác là `Contact`.
- **Kết quả thực tế:** Nhãn menu hiển thị `Contakt` thay vì `Contact`.
- **Test phát hiện:** `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly`.
- **Bằng chứng:** [BUG-006.png](screenshots/BUG-006.png), trace trong artifact `report-buggy`.
- **Ghi chú:** Test PASS trên PROD và FAIL trên BUGGY. Assertion xác nhận nội dung thực tế của nhãn menu là `Contakt`.

## BUG-007 — Bộ lọc giá hiển thị sản phẩm vượt quá giới hạn

- **Chức năng:** Bộ lọc sản phẩm / Lọc theo giá.
- **Môi trường:** Toolshop BUGGY – `https://with-bugs.practicesoftwaretesting.com` (Test PASS trên PROD).
- **Các bước tái hiện:**
  1. Mở trang danh sách sản phẩm Toolshop.
  2. Điều chỉnh thanh trượt giá tối đa về 20.
  3. Quan sát danh sách sản phẩm được hiển thị sau khi áp dụng bộ lọc.
- **Kết quả mong đợi:** Chỉ hiển thị các sản phẩm có giá nhỏ hơn hoặc bằng 20.
- **Kết quả thực tế:** Danh sách vẫn hiển thị sản phẩm có giá vượt quá 20, ví dụ sản phẩm có giá 48.41.
- **Test phát hiện:** `tests/ui/test_filter.py::test_price_slider_max_20_shows_only_products_up_to_20`.
- **Bằng chứng:** [BUG-007.png](screenshots/BUG-007.png), trace trong artifact `report-buggy`.
- **Ghi chú:** Test PASS trên PROD và FAIL trên BUGGY. Assertion xác nhận danh sách sản phẩm vẫn chứa sản phẩm có giá lớn hơn mức tối đa đã chọn.

## Không tính

- Test mô phỏng danh sách sản phẩm rỗng có cùng triệu chứng với BUG-002.
- `POST /carts` trả 404. Cần xác nhận endpoint có được bản BUGGY hỗ trợ.
- Test menu tài khoản dừng ở trang Login. Cần kiểm tra lưu phiên và đăng nhập.
- Test Continue Shopping timeout khi chọn sản phẩm. Cần tái hiện riêng.
