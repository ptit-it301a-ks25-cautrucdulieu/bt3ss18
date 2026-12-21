# Phân tích – Galaxy Cinema CLI (Bài 3)

## 1. Input / Output

- `make_shows()` tạo danh sách 5 suất dạng `[mã, tên phim, giờ HH:MM, ghế trống]` theo thứ tự nhập: S1, S2, S3, S4, S5.
- Xem suất: nhận lựa chọn 1 (giờ tăng dần) hoặc 2 (ghế giảm dần); trả danh sách đã xếp và số lượt Bubble sort. Cùng khóa thì mã tăng dần, không phân biệt hoa thường. Ghế bằng 0 hiển thị `Hết vé`.
- Thêm suất: nhận mã, tên phim, giờ và số ghế. Chỉ thêm khi toàn bộ dữ liệu hợp lệ; lỗi không làm đổi danh sách.
- Đặt vé: nhận mã suất và số vé 1–10. Chỉ trừ ghế khi tìm thấy suất và còn đủ ghế.
- Thoát: kết thúc vòng lặp menu.

## 2. Quy tắc kiểm tra và bẫy

- Giờ phải đúng mẫu hai chữ số `HH:MM`, trong khoảng 08:00–23:59; ví dụ `07:59`, `24:00`, `9:15`, `09:60`, `09-15` đều bị từ chối.
- Mã suất được chuẩn hóa chữ hoa và so sánh không phân biệt hoa thường. Mã rỗng hoặc trùng bị từ chối.
- Tên phim sau khi bỏ khoảng trắng không được rỗng.
- Ghế phải là số nguyên 0–200; số vé phải là số nguyên 1–10.
- Đặt quá số ghế hoặc mã không tồn tại không làm thay đổi số ghế.
- Hàm sắp xếp tạo bản sao, vì vậy xem theo giờ rồi theo ghế không thay đổi lịch gốc.

## 3. Hàm “a đứng trước b”

- Theo giờ: `(giờ_a, mã_a.casefold()) < (giờ_b, mã_b.casefold())`.
- Theo ghế: ghế của a lớn hơn ghế của b; nếu bằng nhau thì mã a nhỏ hơn theo thứ tự không phân biệt hoa thường.

## 4. Bubble sort có cờ dừng sớm

1. Tạo bản sao danh sách.
2. So sánh từng cặp kề nhau; nếu phần tử bên trái không đứng trước phần tử bên phải thì đổi chỗ và bật cờ `swapped`.
3. Kết thúc lượt, tăng bộ đếm lượt.
4. Nếu không có đổi chỗ, dừng ngay; nếu có, tiếp tục với vùng chưa cố định.
5. Trả danh sách mới và số lượt đã chạy.

```mermaid
flowchart TD
    A([Bắt đầu]) --> B[Sao chép danh sách, lượt = 0]
    B --> C[Đặt swapped = False]
    C --> D[So sánh hai phần tử kề nhau]
    D --> E{Sai thứ tự?}
    E -- Có --> F[Đổi chỗ, swapped = True]
    E -- Không --> G{Còn cặp cần so?}
    F --> G
    G -- Có --> D
    G -- Không --> H[Tăng lượt]
    H --> I{swapped = False?}
    I -- Có --> J([Trả kết quả])
    I -- Không --> C
```

## 5. Chạy tay theo giờ trên 5 suất mẫu

Khóa giờ ban đầu: `[19:30, 09:15, 14:00, 10:45, 21:50]`.

| Lượt | Danh sách sau lượt | Cờ đổi chỗ |
|---|---|---|
| Ban đầu | 19:30, 09:15, 14:00, 10:45, 21:50 | — |
| 1 | 09:15, 14:00, 10:45, 19:30, 21:50 | True |
| 2 | 09:15, 10:45, 14:00, 19:30, 21:50 | True |
| 3 | 09:15, 10:45, 14:00, 19:30, 21:50 | False |

Lượt 3 không đổi chỗ nhưng vẫn phải chạy để xác nhận danh sách đã có thứ tự. Vì vậy kết quả là 3 lượt. Nếu lịch đã xếp, lượt đầu không đổi chỗ và dừng sau 1 lượt; nếu chỉ lệch một cặp kề nhau, lượt đầu sửa và lượt thứ hai xác nhận.

## 6. Độ phức tạp

Bubble sort có thời gian tốt nhất O(n) khi danh sách đã xếp (nhờ cờ dừng), xấu nhất O(n²); bộ nhớ phụ O(n) do tạo bản sao để bảo toàn lịch gốc.

## 7. Kiểm thử

`python kiem_tra.py` kiểm tra thứ tự theo giờ/ghế, khóa phụ mã suất, số lượt dừng sớm, các giờ biên, lỗi thêm/đặt vé và việc dữ liệu gốc không bị thay đổi.
