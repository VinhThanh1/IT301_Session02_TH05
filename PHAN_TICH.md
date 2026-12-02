# Phân tích và thiết kế: nhật ký quẹt thẻ Viettel Tower

## 1. Input / Output

| Chức năng            | Dữ liệu nhập (kiểu)                                     | Kết quả in ra khi hợp lệ                                                                                      | Thông báo trong các bẫy                                                                                                                                 |
| :------------------- | :------------------------------------------------------ | :------------------------------------------------------------------------------------------------------------ | :------------------------------------------------------------------------------------------------------------------------------------------------------ |
| 1                    | Số lượt cần xem `k` (str, chuyển sang int)              | In tối đa k lượt gần nhất, mới nhất trước, dạng `i. HH:MM \| mã thẻ`                                          | `Lỗi: Số lượt phải là số nguyên dương`                                                                                                                  |
| 2                    | Mã thẻ (str), giờ quẹt `HH:MM` (str)                    | Ví dụ: `Đã ghi lượt VT5000 lúc 14:00. Tổng 9 lượt.`                                                           | `Lỗi: Mã thẻ phải gồm VT và 4 chữ số`<br>`Lỗi: Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59`<br>`Lỗi: Giờ quẹt không được sớm hơn lượt trước (HH:MM)` |
| 3 (2 tra cứu)        | Lựa chọn tra cứu (str); mã thẻ (str) nếu chọn tra cứu 1 | Tra cứu 1: in số lượt của thẻ. Tra cứu 2: in giờ đông nhất và số lượt                                         | `Lựa chọn không hợp lệ.`                                                                                                                                |
| 4                    | Không cần nhập dữ liệu                                  | In bảng thời gian đếm lượt và tìm giờ đông nhất với n = 20.000, 40.000, 80.000 cùng tỉ lệ so với lần đo trước | Không có                                                                                                                                                |
| Menu chính, menu phụ | Lựa chọn menu (str)                                     | Thực hiện chức năng tương ứng với lựa chọn                                                                    | Menu chính: `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.`<br>Menu phụ: `Lựa chọn không hợp lệ.`                                                 |

## 2. Luồng chương trình

1. Khởi tạo nhật ký quẹt thẻ bằng make_logs()

2. Hiển thị menu chính gồm 5 chức năng

3. Người dùng chọn chức năng

- Chọn 1: Nhập số lượt cần xem, kiểm tra dữ liệu và hiển thị các lượt gần nhất
- Chọn 2: Nhập mã thẻ và giờ quẹt, kiểm tra hợp lệ rồi thêm vào cuối nhật ký
- Chọn 3: Hiển thị menu phụ, cho phép đếm lượt theo mã thẻ hoặc tìm giờ đông nhất
- Chọn 4: Tạo dữ liệu lớn, sử dụng timeit để đo thời gian thực hiện hai thao tác
- Chọn 5: Thông báo Đã lưu nhật ký. Tạm biệt! và kết thúc chương trình

4. Nếu lựa chọn không hợp lệ, in thông báo lỗi và quay lại menu

5. Lặp lại cho đến khi người dùng chọn thoát

## 3. Big-O

| Thao tác                           |              Thời gian              |  Bộ nhớ phụ   | Lý do                                                                                                           |
| :--------------------------------- | :---------------------------------: | :-----------: | :-------------------------------------------------------------------------------------------------------------- |
| `latest(logs, k)`                  |                O(k)                 |     O(k)      | Cắt lấy tối đa k phần tử cuối và đảo thứ tự; tạo danh sách kết quả mới                                          |
| `add_swipe(logs, card, time_text)` |           O(1) trung bình           |     O(1)      | Kiểm tra mã thẻ, phân tích giờ và thêm một phần tử vào cuối danh sách; thao tác append có chi phí O(1) khấu hao |
| `count_card(logs, card)`           |                O(n)                 |     O(1)      | Duyệt toàn bộ nhật ký, chỉ dùng biến đếm và mã thẻ chuẩn hóa                                                    |
| `busiest_hour(logs)`               |                O(n)                 |     O(1)      | Duyệt n lượt và cập nhật mảng cố định gồm 24 bộ đếm giờ                                                         |
| `benchmark(sizes, number)`         | O(number × tổng kích thước dữ liệu) | O(max(sizes)) | Tạo dữ liệu cho từng kích thước và đo lặp lại hai thao tác; dữ liệu lớn nhất được lưu trong lúc đo              |

## 4. Số đo trên máy của bạn

Phiên bản Python, máy đo:

|   n    | Đếm lượt một thẻ (ms) | Giờ đông nhất (ms) |
| :----: | --------------------: | -----------------: |
| 20.000 |                  0,80 |               0,99 |
| 40.000 |                  1,54 |               1,79 |
| 80.000 |                  3,62 |               3,45 |

Nhận xét:
Khi số lượt tăng gấp đôi, thời gian của hai thao tác nhìn chung cũng tăng gần tương ứng, phù hợp với độ phức tạp tuyến tính O(n)
count_card() phải duyệt toàn bộ nhật ký để đếm số lượt của một thẻ, nhưng chỉ cần bộ nhớ phụ O(1)
busiest_hour() duyệt nhật ký một lần và dùng đúng 24 bộ đếm, nên thời gian là O(n) và bộ nhớ phụ là O(1)
Kết quả benchmark có thể dao động giữa các lần chạy do điều kiện máy tính và tải hệ thống
