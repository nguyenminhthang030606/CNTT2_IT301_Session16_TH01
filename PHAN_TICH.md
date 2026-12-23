# Phân tích và thiết kế: bảng giá Bách Hóa Xanh

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem bảng giá | Không | Danh sách tăng dần theo giá | Không |
| Thêm mặt hàng | Tên, giá (str) | Thêm thành công | Tên trống, trùng tên, giá sai |
| Đổi giá | Tên, giá mới (str) | Giá cũ và giá mới | Không tìm thấy, giá sai |
| Xem k món rẻ nhất | k (int) | Danh sách k món rẻ nhất | k không hợp lệ |
| Thoát | Không | Kết thúc chương trình | Không |

## 2. Luồng chương trình

- Khởi tạo danh sách mặt hàng.
- Hiển thị menu và nhận lựa chọn.
- Kiểm tra dữ liệu đầu vào.
- Thực hiện chức năng hoặc thông báo lỗi.
- Quay lại menu đến khi chọn 5.

## 3. Selection sort trên bản chép: giải thuật, lưu đồ, chạy tay

Giải thuật:
- Sao chép từng cặp mặt hàng.
- Tìm phần tử có giá nhỏ nhất trong đoạn chưa xếp.
- Nếu cùng giá thì so sánh tên.
- Đổi chỗ với phần tử đầu đoạn chưa xếp.
- Lặp lại đến khi xếp xong.

Lưu đồ:

Bắt đầu
   |
Sao chép list
   |
Tìm phần tử nhỏ nhất
   |
Đổi chỗ
   |
Đã xếp xong? -- Không --> Tìm tiếp
   |
  Có
   |
Trả kết quả

Chạy tay (đơn vị nghìn đồng):

| Lượt | Danh sách giá |
|---|---|
| Ban đầu | 18, 25, 8, 32, 22 |
| 1 | 8, 25, 18, 32, 22 |
| 2 | 8, 18, 25, 32, 22 |
| 3 | 8, 18, 22, 32, 25 |
| 4 | 8, 18, 22, 25, 32 |

## 4. Số phép so sánh

Công thức: n*(n-1)/2.

Với 5 mặt hàng: 4+3+2+1 = 10 phép so sánh.

| Thao tác | Big-O |
|---|---|
| Tìm mặt hàng | O(n) |
| Thêm mặt hàng | O(n) |
| Đổi giá | O(n) |
| Selection sort | O(n^2) |
| Tìm k món rẻ nhất | O(n^2) |

## 5. Chép từng cặp

items[:] chỉ sao chép list ngoài, các list con vẫn dùng chung.

a = [item[:] for item in items]

Cách này tạo các cặp độc lập, thay đổi giá trong bản chép
không ảnh hưởng list gốc.

Bộ nhớ phụ: O(n).