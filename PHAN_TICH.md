# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem bảng giá | Không | Danh sách tăng dần theo giá | Cùng giá thì xếp theo tên |
| Thêm mặt hàng | Tên, giá (str) | Đã thêm Bí đỏ | Tên trống, trùng tên hoặc giá sai |
| Đổi giá | Tên, giá mới (str) | Đã đổi giá Cà chua: 25000 -> 7000 | Không có mặt hàng hoặc giá sai |
| Xem k món rẻ nhất | k (str) | Danh sách k món rẻ nhất | Số mặt hàng phải từ 1 đến n |
| Thoát | Không | Đang có n mặt hàng. Tạm biệt! | Không |

Các thông báo lỗi:

- Lỗi: Giá phải là số nguyên từ 1000 đến 500000
- Lỗi: Tên mặt hàng không được để trống
- Lỗi: Mặt hàng đã có: hành lá
- Lỗi: Không có mặt hàng Bắp cải
- Lỗi: Số mặt hàng phải từ 1 đến 5
- Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.

## 2. Luồng chương trình

- Khởi tạo danh sách gồm 5 mặt hàng.
- Hiển thị menu và nhận lựa chọn.
- Kiểm tra dữ liệu đầu vào.
- Chọn 1: Sắp xếp và hiển thị bảng giá.
- Chọn 2: Kiểm tra và thêm mặt hàng.
- Chọn 3: Tìm mặt hàng và cập nhật giá.
- Chọn 4: Hiển thị k mặt hàng rẻ nhất.
- Chọn 5: In số mặt hàng và kết thúc.
- Nếu dữ liệu sai, báo lỗi và quay lại menu.

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

### Giải thuật

- B1: Sao chép từng cặp tên và giá.
- B2: Duyệt lần lượt từ i = 0 đến n - 2.
- B3: Gán min_index = i.
- B4: Tìm phần tử có giá nhỏ nhất trong đoạn chưa xếp.
- B5: Nếu cùng giá thì so sánh tên.
- B6: Đổi chỗ phần tử nhỏ nhất với phần tử tại i.
- B7: Lặp lại đến khi hoàn thành.

### Lưu đồ

```mermaid
flowchart TD
    A[Bắt đầu] --> B[Sao chép từng cặp]
    B --> C[i = 0]
    C --> D{i < n - 1?}
    D -->|Có| E[min_index = i]
    E --> F[Tìm phần tử nhỏ nhất theo giá và tên]
    F --> G[Đổi chỗ]
    G --> H[i = i + 1]
    H --> D
    D -->|Không| I[Trả kết quả]
    I --> K[Kết thúc]
```

### Chạy tay trên 5 mặt hàng mẫu

Đơn vị: nghìn đồng/kg.

| Lượt | min_index | Danh sách giá sau lượt |
|---|---|---|
| Ban đầu | - | 18, 25, 8, 32, 22 |
| 1 | 2 | 8, 25, 18, 32, 22 |
| 2 | 2 | 8, 18, 25, 32, 22 |
| 3 | 4 | 8, 18, 22, 32, 25 |
| 4 | 4 | 8, 18, 22, 25, 32 |

Kết quả:

1. Hành lá - 8000 đ/kg
2. Cải ngọt - 18000 đ/kg
3. Cà rốt - 22000 đ/kg
4. Cà chua - 25000 đ/kg
5. Khoai tây - 32000 đ/kg

## 4. Số phép so sánh

Công thức:

C(n) = n*(n-1)/2

- Với 5 mặt hàng: 4+3+2+1 = 10 phép so sánh.
- Với 2000 mặt hàng: 1.999.000 phép so sánh.

Selection sort luôn duyệt hết đoạn chưa xếp để tìm
phần tử nhỏ nhất nên số phép so sánh không thay đổi
dù danh sách đã gần xếp xong.

| Thao tác | Big-O |
|---|---|
| Tìm mặt hàng | O(n) |
| Thêm mặt hàng | O(n) |
| Đổi giá | O(n) |
| Selection sort | O(n²) |
| Tìm k món rẻ nhất | O(n*k) |
| Bộ nhớ phụ | O(n) |

## 5. Chép từng cặp

items[:] chỉ sao chép danh sách ngoài.
Các danh sách con vẫn dùng chung tham chiếu.

Cách sửa:

rows = [item[:] for item in items]

Mỗi mặt hàng có một bản sao riêng.

Ví dụ: Hành lá có giá 8000 đồng.
Sau khi lấy bảng đã xếp, đổi giá gốc thành 30000 đồng.

- Chép list ngoài: bảng đã xếp cũng đổi thành 30000.
- Chép từng cặp: bảng đã xếp vẫn giữ giá 8000.

Nhờ vậy, bảng gốc và bảng đã xếp độc lập với nhau.