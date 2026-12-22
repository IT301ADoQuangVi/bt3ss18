# Phân tích và thiết kế: lịch suất chiếu Galaxy Cinema

## 1. Input / Output

| Chức năng | Input | Output khi hợp lệ | Bẫy và cách xử lý |
|---|---|---|---|
| Xem theo giờ | Lựa chọn 1 | Bản sao danh sách theo giờ tăng dần; cùng giờ thì mã tăng dần; in số lượt Bubble sort | Suất 0 ghế hiển thị `Hết vé`; không làm thay đổi lịch gốc |
| Xem theo ghế | Lựa chọn 2 | Bản sao danh sách theo ghế trống giảm dần; cùng số ghế thì mã tăng dần | S1 đứng trước S5 khi cùng 42 ghế; không làm thay đổi lịch gốc |
| Thêm suất | Mã, tên phim, giờ, số ghế | Thêm `[MÃ, tên phim, HH:MM, ghế]`; in mã đã chuẩn hóa chữ hoa | Mã rỗng/trùng, tên rỗng, giờ sai hoặc ghế không phải số nguyên 0..200 đều báo lỗi, không thêm dữ liệu |
| Đặt vé | Mã suất và số vé | Trừ số ghế, trả số ghế còn lại | Số vé phải 1..10; không có mã hoặc số vé lớn hơn ghế còn lại thì báo lỗi và không đổi số ghế |
| Thoát | Lựa chọn 4 | In `Tạm biệt!` và kết thúc vòng lặp | Lựa chọn menu không hợp lệ thì báo lỗi và quay lại menu |

### Kiểm tra giờ

Giờ phải đúng định dạng hai chữ số giờ, dấu hai chấm, hai chữ số phút (`HH:MM`). Giờ hợp lệ từ `08:00` đến `23:59`. Các giá trị `07:59`, `24:00`, `9:15`, `09:60`, `09-15` và chữ đều bị từ chối.

### Thông báo lỗi nghiệp vụ

- `Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59`
- `Mã suất trống hoặc đã có: <mã>`
- `Tên phim không được để trống`
- `Số ghế phải là số nguyên từ 0 đến 200`
- `Số vé phải từ 1 đến 10`
- `Suất <mã> chỉ còn <k> ghế`
- `Không có suất <mã>`

Lớp giao diện bắt `ValueError` và in thêm tiền tố `Lỗi: `. Hàm nghiệp vụ chỉ kiểm tra, cập nhật dữ liệu và phát sinh lỗi; không gọi `input()` hoặc `print()`.

## 2. Luồng chương trình

1. Tạo lịch ban đầu bằng `make_shows()`.
2. Hiển thị menu chính và nhận lựa chọn.
3. Nếu chọn xem: hiển thị menu phụ, kiểm tra lựa chọn 1 hoặc 2, gọi `sort_shows()`, in từng suất và số lượt.
4. Nếu chọn thêm: nhận mã, tên phim, giờ và ghế; gọi `add_show()`; nếu dữ liệu sai thì bắt lỗi và quay lại menu.
5. Nếu chọn đặt vé: nhận mã và số vé; gọi `book()`; nếu dữ liệu sai thì bắt lỗi và quay lại menu.
6. Nếu chọn thoát: in lời chào và dừng vòng lặp.
7. Nếu lựa chọn menu chính sai: thông báo và tiếp tục vòng lặp.

## 3. Hàm so sánh cho hai cách xếp

Hàm `show_before(a, b, mode)` trả về True khi suất `a` cần đứng trước suất `b`.

- Theo giờ (`mode="gio"`): so sánh bộ `(giờ, mã không phân biệt hoa thường)` theo thứ tự tăng dần.
- Theo ghế (`mode="ghe"`): so sánh bộ `(-số ghế, mã không phân biệt hoa thường)` theo thứ tự tăng dần. Dấu âm giúp số ghế lớn hơn đứng trước.
- Vì mã là tiêu chí phụ nên hai suất cùng giờ hoặc cùng số ghế luôn được xếp theo mã.

## 4. Bubble sort có cờ

### Các bước

1. Tạo bản sao từng dòng của lịch gốc để việc xem không sửa dữ liệu ban đầu.
2. Duyệt các cặp phần tử kề nhau từ đầu danh sách.
3. Nếu phần tử bên trái không đứng trước phần tử bên phải theo `show_before`, đổi chỗ chúng và bật cờ `swapped = True`.
4. Kết thúc một lượt, tăng bộ đếm lượt.
5. Nếu cả lượt không đổi chỗ nào, dừng sớm. Nếu có đổi chỗ, tiếp tục lượt kế tiếp với đoạn cuối đã đúng vị trí.

### Lưu đồ

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Tạo bản sao danh sách]
    B --> C[Đặt lượt và swapped = False]
    C --> D[Duyệt các cặp kề nhau]
    D --> E{Trái đứng trước phải?}
    E -- Không --> F[Đổi chỗ, swapped = True]
    E -- Có --> G[Giữ nguyên]
    F --> H{Còn cặp cần xét?}
    G --> H
    H -- Có --> D
    H -- Không --> I[Tăng số lượt]
    I --> J{swapped = False?}
    J -- Có --> K([Kết thúc])
    J -- Không --> L{Còn lượt?}
    L -- Có --> C
    L -- Không --> K
```

### Chạy tay theo giờ trên 5 suất mẫu

Danh sách ban đầu theo thứ tự nhập:

`[S1 19:30, S2 09:15, S3 14:00, S4 10:45, S5 21:50]`

| Lượt | Danh sách sau lượt | Cờ đổi chỗ |
|---|---|---|
| Ban đầu | S1 19:30, S2 09:15, S3 14:00, S4 10:45, S5 21:50 | Chưa chạy |
| 1 | S2 09:15, S3 14:00, S4 10:45, S1 19:30, S5 21:50 | True |
| 2 | S2 09:15, S4 10:45, S3 14:00, S1 19:30, S5 21:50 | True |
| 3 | S2 09:15, S4 10:45, S3 14:00, S1 19:30, S5 21:50 | False |

Ở lượt 1, các phần tử lớn dần được đẩy về cuối: S1 đổi chỗ với S2, S3, S4. Ở lượt 2, S3 đổi chỗ với S4. Lượt 3 không đổi chỗ vì danh sách đã đúng thứ tự. Tuy nhiên vẫn phải chạy lượt 3 để xác nhận không còn cặp kề nhau sai thứ tự, do đó kết quả là 3 lượt.

### Số lượt và độ phức tạp

- Danh sách rỗng hoặc chỉ có một suất: 0 lượt.
- Danh sách đã có từ hai suất và đang đúng thứ tự: 1 lượt kiểm tra, không đổi chỗ, rồi dừng.
- Nếu chỉ lệch một cặp kề nhau: lượt đầu đổi chỗ, lượt thứ hai xác nhận đã đúng, tổng 2 lượt.
- Bubble sort có cờ có thời gian tốt nhất O(n) khi dữ liệu đã xếp; trung bình và xấu nhất O(n²). Bản sao danh sách cần O(n) bộ nhớ.
- Không dùng `sort()` hoặc `sorted()`; danh sách gốc luôn giữ nguyên thứ tự nhập.
