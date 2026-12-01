# Báo cáo lỗi Toolshop BUGGY

Chạy CI trên nhánh Sprint cuối và tải artifact `report-buggy`. Chỉ ghi lỗi sản phẩm đã xác nhận bằng test đỏ, trace hoặc ảnh, và bước tái hiện bằng tay. Nhiều test cùng phát hiện một lỗi chỉ ghi một mã lỗi.

| Mã | Chức năng | Mô tả | Mức độ | Test phát hiện |
|---|---|---|---|---|

## Chi tiết lỗi

Với mỗi lỗi, ghi mã BUG-001, BUG-002... và đầy đủ các mục sau.

### BUG-001

- Chức năng:
- Môi trường và lượt CI:
- Bước tái hiện:
  1. Bước đầu.
  2. Thao tác gây lỗi.
  3. Quan sát kết quả.
- Kết quả mong đợi:
- Kết quả thực tế:
- Test phát hiện:
- Bằng chứng: `docs/screenshots/BUG-001.png`, trace trong artifact `report-buggy`.

## Không tính

Ghi các test đỏ do môi trường, dữ liệu hoặc lỗi trong test sau khi đã kiểm tra trace và thử tái hiện.
