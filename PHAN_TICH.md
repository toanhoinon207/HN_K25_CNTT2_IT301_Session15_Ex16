# Phân tích và thiết kế: điểm đánh giá tài xế

## 1. Input / Output

| Hàm | Đầu vào (kiểu dữ liệu) | Trả về khi hợp lệ | Trả về trong các bẫy |
|---|---|---|---|
| `averages_v1` | `ratings`: list các tuple `(mã_tài_xế, số_sao)`; `drivers`: list mã tài xế | Dictionary `{mã_tài_xế: (điểm_trung_bình, số_lượt_đánh_giá)}` | Không có đánh giá hợp lệ: `(None, 0)`. Bỏ qua mã tài xế không nằm trong `drivers` và số sao không hợp lệ. |
| `averages_v2` | Giống `averages_v1` | Dictionary có kết quả giống `averages_v1` | Giống `averages_v1`. |
| `warning_lines` | `ratings`: list tuple; `drivers`: list mã tài xế; `threshold`: số thực | List chuỗi cảnh báo cho tài xế có ít nhất 3 đánh giá hợp lệ và trung bình nhỏ hơn `threshold` | Không có tài xế cần nhắc nhở: `["Không có tài xế cần nhắc nhở"]`. |

## 2. Giải pháp 1

Ý tưởng:

- Với mỗi tài xế trong danh sách drivers, duyệt toàn bộ danh sách ratings để tìm các đánh giá thuộc tài xế đó.
- Nếu mã tài xế trùng nhau và số sao hợp lệ thì cộng số sao vào total và tăng count.
- Sau khi duyệt xong, tính điểm trung bình bằng total / count. Nếu không có đánh giá hợp lệ thì trả về (None, 0).

Minh họa trên ví dụ ở mục 1:

Danh sách tài xế: `["TX1001", "TX1002", "TX1003", "TX1004"]`

Danh sách đánh giá:

| Mã tài xế | Số sao | Xử lý |
|---|---:|---|
| TX1001 | 5 | Hợp lệ |
| TX1002 | 3 | Hợp lệ |
| tx1001 | 4 | Hợp lệ sau chuẩn hóa |
| TX1003 | 4 | Hợp lệ |
| TX1002 | 4 | Hợp lệ |
| TX1002 | 3 | Hợp lệ |
| TX1003 | 6 | Bỏ qua |
| TX1003 | 3 | Hợp lệ |
| TX1002 | 0 | Bỏ qua |
| TX1009 | 5 | Bỏ qua vì không có trong danh sách |
| TX1003 | 4 | Hợp lệ |
| TX1001 | 5 | Hợp lệ |

Kết quả:

| Tài xế | Tổng sao | Số đánh giá | Trung bình |
|---|---:|---:|---:|
| TX1001 | 14 | 3 | 4.67 |
| TX1002 | 10 | 3 | 3.33 |
| TX1003 | 11 | 3 | 3.67 |
| TX1004 | 0 | 0 | `None` |

Mã giả:

```text
Tạo dictionary result rỗng

Với mỗi tài xế trong drivers:
    Chuẩn hóa mã tài xế
    Đặt total = 0
    Đặt count = 0

    Duyệt toàn bộ ratings:
        Chuẩn hóa mã tài xế trong đánh giá

        Nếu mã trùng nhau và số sao hợp lệ:
            Cộng số sao vào total
            Tăng count lên 1

    Nếu count bằng 0:
        Lưu (None, 0) vào result
    Ngược lại:
        Tính trung bình và làm tròn 2 chữ số
        Lưu (trung bình, count) vào result

Trả về result
```

## 3. Giải pháp 2

Ý tưởng:

- Sử dụng hai dictionary để lưu tổng số sao và số lượt đánh giá của từng tài xế.
- Đầu tiên, khởi tạo hai dictionary với các tài xế cần xét. Sau đó chỉ duyệt danh sách ratings một lần để cộng dồn dữ liệu.
- Cuối cùng, duyệt danh sách drivers để tính trung bình và tạo dictionary kết quả.

Minh họa trên ví dụ ở mục 1:

Sau khi khởi tạo:

| Tài xế | `totals` | `counts` |
|---|---:|---:|
| TX1001 | 0 | 0 |
| TX1002 | 0 | 0 |
| TX1003 | 0 | 0 |
| TX1004 | 0 | 0 |

Sau khi duyệt hết các đánh giá hợp lệ:

| Tài xế | `totals` | `counts` |
|---|---:|---:|
| TX1001 | 14 | 3 |
| TX1002 | 10 | 3 |
| TX1003 | 11 | 3 |
| TX1004 | 0 | 0 |

Từ hai dictionary trên, tính được kết quả:
```python
{
    "TX1001": (4.67, 3),
    "TX1002": (3.33, 3),
    "TX1003": (3.67, 3),
    "TX1004": (None, 0)
}

Mã giả:

```text
Tạo hai dictionary totals và counts

Với mỗi tài xế trong drivers:
    Chuẩn hóa mã tài xế
    Khởi tạo tổng sao bằng 0
    Khởi tạo số đánh giá bằng 0

Duyệt ratings đúng một lần:
    Nếu số sao hợp lệ:
        Chuẩn hóa mã tài xế

        Nếu tài xế nằm trong totals:
            Cộng số sao vào totals
            Tăng counts lên 1

Tạo dictionary result

Với mỗi tài xế trong drivers:
    Nếu counts bằng 0:
        Lưu (None, 0)
    Ngược lại:
        Tính trung bình và làm tròn 2 chữ số
        Lưu (trung bình, số đánh giá)

Trả về result
```

## 4. Đo thời gian và số thao tác

| Kích thước | Giải pháp 1 (giây) | Giải pháp 2 (giây) | Số thao tác GP1 | Số thao tác GP2 |
|---|---|---|---|---|
| 10.000 | 1.091495900414884 | 0.005506400018930435 | 10.000.000 | 12.000 |
| 20.000 | 2.3874430004507303 | 0.004523100331425667 | 40.000.000 | 24.000 |
| 40.000 | 19.856506600044668 | 0.009613200090825558 | 160.000.000 | 48.000 |

Phiên bản Python và máy đo: 3.15.3 - Windows-11-10.0.26300-SP0

## 5. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Thời gian (Big-O) | O(n * k) | O(n + k) trung bình |
| Bộ nhớ phụ (Big-O) | O(k) | O(k) |
| Kết quả đo | Thời gian tăng nhanh khi n và k tăng | Thường nhanh hơn rõ rệt khi dữ liệu lớn |
| Dễ đọc, dễ bảo trì | Dễ hiểu vì xử lý từng tài xế riêng biệt | Cần hiểu cách sử dụng dictionary để cộng dồn |
| Phù hợp với bối cảnh | Phù hợp dữ liệu nhỏ | Phù hợp dữ liệu lớn, cần xử lý nhiều đánh giá |

Giải pháp được chọn và lý do: Chọn giải pháp 2 vì chỉ cần duyệt danh sách đánh giá một lần để cộng dồn tổng số sao và số lượt đánh giá của từng tài xế.

## 6. Chạy tay

| Bước | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| 1 | Lấy TX1001, duyệt 12 đánh giá và tìm được 3 đánh giá hợp lệ. | Khởi tạo tổng sao và số đánh giá cho 4 tài xế. |
| 2 | Lấy TX1002, duyệt lại 12 đánh giá và tìm được 3 đánh giá hợp lệ. | Duyệt 12 đánh giá đúng một lần, cộng dồn dữ liệu cho từng tài xế hợp lệ. |
| 3 | Lấy TX1003, duyệt lại 12 đánh giá và tìm được 3 đánh giá hợp lệ. | Tính trung bình cho TX1001, TX1002, TX1003 và TX1004. |
| 4 | Lấy TX1004, duyệt lại 12 đánh giá nhưng không tìm thấy đánh giá hợp lệ. | Trả về dictionary kết quả. |
| 5 | Trả về dictionary kết quả. | Kết thúc. |

Số phép so sánh: giải pháp 1 48, giải pháp 2 12