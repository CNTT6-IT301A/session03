# Phân tích và thiết kế: bảng xếp hạng Liên Quân

## 1. Input / Output

| Chức năng | Dữ liệu nhập | Kết quả hợp lệ | Các bẫy dữ liệu |
|---|---|---|---|
| 1. Xem top k | k là chuỗi nhập vào, ép sang số nguyên dương | In `<hạng>. <tên> - <điểm> điểm`; k lớn hơn n thì in hết | k 0, âm, rỗng hoặc không phải số nguyên: `Lỗi: Số người phải là số nguyên dương` |
| 2. Cập nhật điểm | Tên chuỗi; điểm trận chuỗi dạng số nguyên trong [-100, 100] | Cập nhật điểm và in `<tên> có <điểm mới> điểm, hạng <h>/<n>.` | Không có tên: `Lỗi: Không có người chơi <tên>`; điểm sai: `Lỗi: Điểm trận phải là số nguyên từ -100 đến 100`; trừ quá sâu thì điểm bằng 0 |
| 3. Tra cứu hạng | Tên chuỗi, bỏ khoảng trắng và không phân biệt hoa/thường | `Hạng của <tên>: <h>/<n> (<điểm> điểm).` | Không có tên: `Không có người chơi <tên>` |
| 4. Đo hiệu năng | Chọn 4 trong menu; n = 500, 1000, 2000 | In bảng n, thời gian bản cũ và bản mới | Dữ liệu đo không làm thay danh sách đăng ký |
| 5. Thoát | Chọn 5 | `Đã khóa bảng xếp hạng. GG!` và kết thúc | Menu sai: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

Luồng chương trình chính:

1. Tạo bản sao danh sách đăng ký mẫu bằng `make_players()`.
2. In menu và đọc lựa chọn.
3. Gọi hàm top, cập nhật, tra hạng hoặc benchmark tương ứng.
4. Hàm nghiệp vụ không gọi `input()` hoặc `print()`; menu tự kiểm tra dữ liệu nhập.
5. Khi gặp dữ liệu sai, in thông báo lỗi và quay lại menu.
6. Chọn 5 thì in dòng khóa bảng và kết thúc.

## 2. Phân tích bản cũ

| Hàm | Việc làm | Số bước theo n | Big-O |
|---|---|---|---|
| top_slow | Sao chép danh sách, tìm phần tử điểm cao nhất rồi xóa khỏi pool lặp đến k | Với k=n cần khoảng n + (n-1) + ... + 1 thao tác duyệt | O(n^2) |
| rank_slow | Gọi `top_slow` để dựng toàn bộ bảng rồi tìm tên | Dựng bảng O(n^2), sau đó duyệt tối đa n phần tử | O(n^2) |

`rank_slow` phải trả hạng theo thứ tự điểm, nhưng lại dựng toàn bộ bảng bằng `top_slow` dù chỉ cần tìm một người. Vì vậy tra hạng một người vẫn tốn công như xây lại toàn bộ bảng.

## 3. Thiết kế bản mới; bằng điểm

`top_fast` dùng `sorted(players, key=lambda player: -player[1])`. Python sắp bằng điểm giảm dần và bảo đảm tính ổn định, nên người có cùng điểm sẽ giữ đúng thứ tự đăng ký ban đầu. Sau đó chỉ lấy `ranked[:k]`; danh sách gốc không đổi.

`rank_fast` trước hết tìm người cần tra bằng một lượt duyệt. Sau đó duyệt danh sách một lần để cộng:

- người có điểm cao hơn;
- người có cùng điểm nhưng đứng trước trong danh sách đăng ký.

Hạng bằng số người ở trên cộng 1. Cách này không sắp xếp và không gọi bản cũ.

| Hàm | Thời gian | Bộ nhớ |
|---|---|---|
| `top_fast(players, k)` | O(n log n) | O(n) cho danh sách sắp xếp |
| `rank_fast(players, name)` | O(n) | O(1) |

## 4. Big-O và số đo

Phiên bản Python, máy đo:

| n | Bản cũ (ms) | Bản mới (ms) |
|---|---|---|
| 500 | 11.4415 | 0.1009 |
| 1000 | 30.8392 | 0.2129 |
| 2000 | 123.1934 | 0.3058 |

Số đo chạy trên Python 3.11 của máy làm bài bằng `timeit` một lần cho mỗi n.

## Nghiên cứu mở rộng

| Dữ liệu 200.000 số | Thời gian sorted (ms) |
|---|---|
| Ngẫu nhiên | 59.23 |
| Đã xếp | 6.87 |
| Xếp ngược | 4.98 |
| Đã xếp, đảo 1% | 8.19 |

Số đo trong `nghien_cuu.py` được chạy trên máy làm bài bằng `timeit` một lần.

Tính ổn định nghĩa là thuật toán sắp xếp giữ nguyên thứ tự tương đối của các phần tử có cùng khóa. Chẳng hạn hai người cùng 2350 điểm đăng ký ShadowFox trước KiraVN thì hai người đó vẫn giữ thứ tự đó sau sắp. `top_fast` cần tính ổn định để ShadowFox đứng hạng 1 và KiraVN đứng hạng 2.

Python dùng Timsort cho `sorted()` và `list.sort()`. Timsort kết hợp merge sort và insertion sort, tìm các đoạn dữ liệu đã có thứ tự gọi là runs rồi trộn các runs. Với dữ liệu gần như đã xếp, Timsort cần ít runs và ít lần di chuyển, nên nhanh hơn dữ liệu ngẫu nhiên. Trường hợp tốt gần O(n), trường hợp tổng quát O(n log n).

Nguồn đã đọc:

1. Python Documentation — Sorting HOW TO: https://docs.python.org/3/howto/sorting.html
2. Python Documentation — built-in `sorted`: https://docs.python.org/3/library/functions.html#sorted
3. Python Wiki — Timsort và sorting algorithms: https://wiki.python.org/moin/HowTo/Sorting
