# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng            | Dữ liệu nhập (kiểu)                    | Kết quả in ra khi hợp lệ                              | Thông báo trong các bẫy                                       |
| -------------------- | -------------------------------------- | ----------------------------------------------------- | ------------------------------------------------------------- |
| 1. Xem lượt gần nhất | Số lượt cần xem k (số nguyên dương)    | Danh sách k lượt gần nhất, mới nhất trước             | Lỗi: Số lượt phải là số nguyên dương                          |
| 2. Ghi lượt mới      | Mã thẻ và giờ HH\:MM (chuỗi)           | Đã ghi lượt thẻ, giờ quẹt và tổng số lượt             | Lỗi mã thẻ, sai định dạng giờ hoặc giờ mới sớm hơn lượt trước |
| 3. Tra cứu           | Mã thẻ hoặc lựa chọn tìm giờ đông nhất | Số lượt của thẻ hoặc giờ có nhiều lượt nhất           | Lựa chọn không hợp lệ                                         |
| 4. Đo hiệu năng      | Không cần nhập dữ liệu                 | Bảng thời gian chạy với 20.000, 40.000 và 80.000 lượt | Không có                                                      |
| Menu chính, menu phụ | Số lựa chọn                            | Chuyển đến chức năng tương ứng                        | Lựa chọn không hợp lệ                                         |

## 2. Luồng chương trình

- Khởi tạo nhật ký bằng `make_logs()`
- Hiển thị menu chính và nhận lựa chọn của người dùng
- Nếu chọn 1, nhập số lượt cần xem, lấy các lượt mới nhất và in ra theo thứ tự mới nhất trước
- Nếu chọn 2, nhập mã thẻ và giờ quẹt, kiểm tra dữ liệu rồi thêm lượt mới vào cuối nhật ký
- Nếu chọn 3, hiển thị menu phụ để đếm lượt theo thẻ hoặc tìm giờ đông nhất
- Nếu chọn 4, chạy benchmark với ba kích thước dữ liệu và in bảng kết quả
- Nếu chọn 5, in lời chào tạm biệt và kết thúc chương trình
- Nếu nhập lựa chọn không hợp lệ, thông báo lỗi và quay lại menu

## 3. Big-O

| Thao tác            | Thời gian | Bộ nhớ phụ | Lý do                                                     |
| ------------------- | --------- | ---------- | --------------------------------------------------------- |
| Xem k lượt gần nhất | O(k)      | O(k)       | Lấy k phần tử cuối, đảo ngược và tạo danh sách kết quả    |
| Thêm lượt mới       | O(1)      | O(1)       | Kiểm tra dữ liệu và thêm một phần tử vào cuối danh sách   |
| Đếm lượt theo thẻ   | O(n)      | O(1)       | Duyệt toàn bộ nhật ký và dùng một biến đếm                |
| Tìm giờ đông nhất   | O(n)      | O(1)       | Duyệt nhật ký một lần và dùng danh sách 24 bộ đếm cố định |

Trong đó n là tổng số lượt quẹt, k là số lượt cần xem

## 4. Số đo trên máy của bạn

Phiên bản Python: Python 3.14

Máy đo: Máy tính cá nhân sử dụng Windows

| n      | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
| ------ | --------------------- | ------------------ |
| 20.000 | Điền số đo thực tế    | Điền số đo thực tế |
| 40.000 | Điền số đo thực tế    | Điền số đo thực tế |
| 80.000 | Điền số đo thực tế    | Điền số đo thực tế |

Nhận xét: Khi số lượt quẹt tăng gấp đôi, thời gian thực hiện hai thao tác thường cũng tăng theo vì cả hai đều có độ phức tạp O(n), nhưng kết quả đo thực tế có thể chênh lệch do cấu hình máy và các chương trình đang chạy cùng lúc, không nên kết luận Big-O chỉ dựa vào một lần đo mà cần so sánh ở nhiều kích thước dữ liệu