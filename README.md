# toolshop-automation-NhungHau

[![CI](https://github.com/ngthmhau/toolshop-automation-NhungHau/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/ngthmhau/toolshop-automation-NhungHau/actions/workflows/ci.yml)

## Kết quả CI

![CI xanh](docs/screenshots/ci-green.png)

## Trace Viewer

![Trace Viewer](docs/screenshots/trace-viewer.png)

## Phân công

| Thành viên | GitHub account | Phần việc trong repo |
|---|---|---|
| Nhung | https://github.com/nhungdth136/ | Test API, UI và các thay đổi trong Sprint 2 |
| Hậu | https://github.com/ngthmhau | Framework, smoke test, BDD, CI và phần Sprint cuối |

## Cài đặt và chạy

Yêu cầu Python 3.12. Trong PowerShell tại thư mục gốc repo:

```powershell
py -3.12 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m playwright install chromium firefox webkit
Copy-Item .env.example .env
python -m pytest
```

Mặc định `.env` trỏ tới Toolshop PROD. Để chạy cùng bộ test trên BUGGY ở máy cá nhân, đặt biến môi trường trong chính PowerShell đang chạy test:

```powershell
$env:BASE_URL = "https://with-bugs.practicesoftwaretesting.com"
$env:API_URL = "https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX = "/#"
python -m pytest --browser chromium --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

GitHub Actions dựng Toolshop bằng Docker cho từng job. Ba job PROD chạy Chromium, Firefox và WebKit. Job BUGGY chạy toàn bộ test trên Chromium và lưu báo cáo cùng trace trong artifact `report-buggy`.

## Test case

| ID | Chức năng | Mô tả và các bước | Dữ liệu | Kết quả mong đợi |
|---|---|---|---|---|
| UI-01 | Tìm kiếm | Mở trang chủ, tìm sản phẩm | `pliers` | Các kết quả có tên chứa `pliers` |
| UI-02 | Tìm kiếm BDD | Mở trang chủ, tìm từ khóa không có hàng | `zzznothing999`, `no-such-tool-842` | Hiện thông báo không có kết quả |
| UI-03 | Sắp xếp | Mở trang chủ, chọn giá tăng dần | `price,asc` | Giá sản phẩm tăng dần |
| UI-04 | Lọc sản phẩm | Mở trang chủ, chọn Hammer | Hammer | Danh sách có sản phẩm |
| UI-05 | Chi tiết sản phẩm | Mở một sản phẩm từ danh sách | Sản phẩm trong test | Tên và giá đúng |
| UI-06 | Giỏ hàng | Thêm hai sản phẩm, mở giỏ | Combination Pliers, số lượng 2 | Thành tiền bằng đơn giá nhân số lượng |
| UI-07 | Đăng nhập | Gửi biểu mẫu rỗng hoặc thông tin sai | Email, mật khẩu rỗng hoặc sai | Hiện lỗi xác thực tương ứng |
| UI-08 | Liên hệ | Gửi biểu mẫu rỗng | Subject và Message rỗng | Hiện lỗi bắt buộc |
| API-01 | Sản phẩm | Lấy trang đầu và tìm sản phẩm | Từ khóa trong `data/search_keywords.json` | Có phân trang, dữ liệu hợp lệ, tên khớp từ khóa |
| API-02 | Người dùng | Đăng ký thiếu dữ liệu và gọi hồ sơ với token | Payload rỗng, tài khoản test | Trả lỗi dữ liệu thiếu, hồ sơ đúng chủ tài khoản |
| API-03 | Giỏ hàng | Tạo giỏ rồi thêm sản phẩm | Số lượng 2 | API lưu đúng số lượng |

## Báo cáo lỗi BUGGY

Xem [báo cáo lỗi BUGGY](docs/BUG_REPORT.md). Mỗi lỗi cần bước tái hiện, kết quả thực tế, ảnh và trace từ artifact CI.

## Sử dụng AI

| Test | Công cụ | AI viết gì | Sai ở đâu | Em sửa thành | Commit |
|---|---|---|---|---|---|
| `test_contact_without_subject_shows_error` | ChatGPT | Tạo test gửi biểu mẫu liên hệ thiếu Subject | Chỉ kiểm lỗi đầu tiên có hiển thị, nên một lỗi khác cũng làm test xanh | Kiểm đúng nội dung `Subject is required` qua page object | 164cc5c (AI draft), e7b7323 (review và fix)|
