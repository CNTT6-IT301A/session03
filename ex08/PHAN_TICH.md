# Phân tích và thiết kế: kiểm tra voucher Lazada

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1. Xem lô voucher | Chọn `1` hoặc `2`; nếu chọn `2` nhập k dạng số nguyên | Toàn bộ: danh sách theo thứ tự phát và dòng tổng. Gần nhất: k voucher được in mới nhất trước | Lô rỗng: `Lô voucher đang trống.`; k sai: `Lỗi: Số voucher phải là số nguyên dương` |
| 2. Phát thêm voucher | Mã voucher dạng chuỗi, giá trị dạng chuỗi | `Đã phát <mã> trị giá <giá>k. Lô có <n> voucher.` | Mã sai hoặc giá trị sai không thêm voucher, in hai thông báo lỗi tương ứng |
| 3. Kiểm tra mã trùng | Chọn giải pháp `1` hoặc `2` | `Mã trùng: <mã> (<k> lần), ...` với mã tăng dần | Lô rỗng/một mã không trùng: `Không có mã trùng.`; menu sai: `Lựa chọn không hợp lệ.` |
| 4. Đo so sánh | Không nhập dữ liệu bổ sung | Bảng thời gian cho n = 1000, 2000, 4000; có thêm tỉ lệ tăng khi từ dòng trước | Không có bẫy nhập riêng |
| 5. Thoát | Chọn `5` | `Đã khóa lô voucher. Tạm biệt!` | Chọn ngoài 1-5: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

## 2. Luồng chương trình

1. Tạo bản sao lô voucher mẫu bằng `make_vouchers()`.
2. In menu chính rồi đọc lựa chọn.
3. Lựa chọn 1: mở menu xem, in toàn bộ kèm tổng hoặc k voucher mới nhất.
4. Lựa chọn 2: đọc mã và giá trị, chuẩn hóa mã hoa, kiểm tra dữ liệu rồi phát thêm.
5. Lựa chọn 3: chọn một trong hai giải pháp, in kết quả mã trùng theo thứ tự tăng dần.
6. Lựa chọn 4: tạo lô giả lập từng kích thước và đo bằng `timeit`.
7. Lựa chọn 5: in lời tạm biệt và kết thúc vòng lặp.
8. Lựa chọn sai: in thông báo lỗi và quay lại menu chính.

## 3. Hai giải pháp tìm mã trùng

### Giải pháp 1

Ý tưởng: với từng voucher, đếm xem mã đó xuất hiện bao nhiêu lần bằng cách duyệt lại toàn bộ lô. Nếu số lần ít nhất 2 và đây là vị trí đầu tiên của mã, thêm mã vào kết quả. Cuối cùng sắp xếp theo mã.

Mô phỏng trên lô mẫu:

```text
LZ8K2Q1A xuất hiện 3 lần -> ("LZ8K2Q1A", 3)
LZ3M9P0B xuất hiện 2 lần -> ("LZ3M9P0B", 2)
LZ7T4R2C xuất hiện 1 lần -> bỏ
LZ1X5W6D xuất hiện 1 lần -> bỏ
Sắp xếp mã -> LZ3M9P0B, LZ8K2Q1A
```

Mã giả:

```text
kết_quả = []
cho mỗi phần_tử ở vị trí i:
    mã = phần_tử.mã
    nếu mã xuất hiện ít nhất 2 lần:
        nếu mã chưa được thêm:
            kết_quả.thêm((mã, số lần xuất hiện))
sắp_xếp(kết_quả theo mã)
trả kết_quả
```

### Giải pháp 2

Ý tưởng: dùng từ điển `dict` để đếm số lần xuất hiện trong một lần duyệt. Sau đó chỉ giữ những mã có số lần lớn hơn hoặc bằng 2 và sắp xếp theo mã.

Mô phỏng trên lô mẫu:

```text
LZ8K2Q1A -> 1 -> 2 -> 3
LZ3M9P0B -> 1 -> 2
LZ7T4R2C -> 1
LZ1X5W6D -> 1
Lọc số lần >= 2 và sắp xếp -> [(LZ3M9P0B, 2), (LZ8K2Q1A, 3)]
```

Mã giả:

```text
bộ_đếm = {}
cho voucher trong lô:
    bộ_đếm[mã] += 1
kết_quả = [(mã, số) cho mã, số trong bộ_đếm nếu số >= 2]
sắp_xếp(kết_quả theo mã)
trả kết_quả
```

## 4. So sánh

| Tiêu chí | Giải pháp 1 | Giải pháp 2 |
|---|---|---|
| Tốc độ (Big-O, số đo) | Khoảng O(n²) do duyệt lại lô; chậm nhanh gấp nhiều lần khi n tăng | O(n) để đếm và khoảng O(m log m) để sắp xếp m mã; nhanh và ổn định |
| Bộ nhớ phụ | O(k), k là số mã trùng | O(m), m là số mã khác nhau trong lô |
| Độ dễ đọc | Dễ hình dung nhưng cần theo dõi điều kiện tránh mã trùng lặp trong kết quả | Rất dễ đọc nhờ dict đếm |
| Dễ bảo trì | Logic đếm và lọc ở nhiều bước, ít tiện khi lô lớn | Tách rõ bước đếm, lọc và sắp xếp |
| Phù hợp lô 200.000 mã | Không phù hợp vì độ phức tạp gần O(n²) | Rất phù hợp; bộ kiểm tra đạt giới hạn 2 giây |

Phiên bản Python: 3.15.2

Số đo trên máy chạy bài:

| n | Giải pháp 1 (ms) | Giải pháp 2 (ms) |
|---|---|---|
| 1.000 | 32.8 | 0.2 |
| 2.000 | 137.0 (x4.2) | 0.4 (x2.0) |
| 4.000 | 523.7 (x3.8) | 0.7 (x1.6) |

Lựa chọn và lý do:

Chọn giải pháp 2 cho lô 200.000 mã vì dùng từ điển và chỉ duyệt lô một lần. Số đo cho thấy giải pháp 2 rõ rệt nhanh hơn giải pháp 1, chạy trong giới hạn 2 giây của bài kiểm tra và không làm thay đổi thứ tự lô. Giải pháp 1 vẫn đúng nhưng khi dữ liệu lớn dễ chậm do phải dò lại cả lô nhiều lần.
