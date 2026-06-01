# Phân Tích Lỗi Và Sửa Code
# (1) Phân Tích Các Lỗi
# Câu hỏi 1: Sau khi chạy express_orders.insert(0, "GE100-FAST"), danh sách thay đổi như thế nào?
# Trước insert

# Sau insert

# ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# ["GE100-FAST", "GE101", "GE102-WRONG", "GE103-CANCEL"]

# → Phần tử "GE100-FAST" được chèn vào đầu, các phần tử cũ bị đẩy lùi sang phải.

# Câu hỏi 2: Vì sao express_orders[1] = "GE102-UPDATED" sửa nhầm đơn hàng "GE101"?
# Sau khi chèn "GE100-FAST":

# Index

# 0

# 1

# 2

# 3

# Giá trị

# GE100-FAST

# GE101

# GE102-WRONG

# GE103-CANCEL

# → express_orders[1] trỏ vào "GE101", không phải "GE102-WRONG"!

# → Code gán sai vị trí → sửa "GE101" thành "GE102-UPDATED".

# Câu hỏi 3: Sau khi chèn "GE100-FAST", "GE102-WRONG" nằm ở đâu?
# Index

# 0

# 1

# 2

# 3

# Giá trị

# GE100-FAST

# GE101

# GE102-WRONG

# GE103-CANCEL

# → "GE102-WRONG" đang ở index 2.

# Câu hỏi 4: Vì sao express_orders.pop(3) không xóa đúng đơn hàng bị hủy?
# Nguyên nhân

# Giải thích

# pop(3) xóa theo index = 3

# Index 3 là GE103-CANCEL → xóa đúng

# Nhưng code trước đó sửa sai "GE101" thành "GE102-UPDATED"

# Đây mới là vấn đề chính

# → Code chạy không lỗi nhưng logic nghiệp vụ sai!

# Câu hỏi 5: Nếu muốn xóa đúng "GE103-CANCEL", nên dùng remove() như thế nào?
# python

# Copy code
# express_orders.remove("GE103-CANCEL")  # Xóa theo giá trị, không phải index
# Câu hỏi 6: Phương thức pop() không truyền index sẽ lấy phần tử ở đâu?
# Cú pháp

# Hành động

# pop()

# Lấy phần tử cuối cùng (index -1)

# pop(0)

# Lấy phần tử đầu tiên (index 0)

# → Code cũ dùng pop() → lấy GE104 (phần tử cuối), không phải "GE100-FAST".

# Câu hỏi 7: Vì sao current_order = express_orders.pop() lấy sai đơn hàng?
# Giải thích

# pop() mặc định lấy **phần tử cuối cùng

# Lẽ ra phải dùng pop(0) để lấy phần tử đầu tiên ("GE100-FAST")

# Câu hỏi 8: Muốn lấy đơn hàng đầu tiên để giao, cần viết lệnh như thế nào?
# python

# Copy code
# current_order = express_orders.pop(0)  # Lấy phần tử tại index 0
# Câu hỏi 9: Cần sửa lại những dòng nào?
# Dòng lỗi

# Sửa thành

# express_orders[1] = "GE102-UPDATED"

# express_orders[2] = "GE102-UPDATED" (vì GE102-WRONG ở index 2)

# express_orders.pop(3)

# express_orders.remove("GE103-CANCEL")

# current_order = express_orders.pop()

# current_order = express_orders.pop(0)

# (2) Sửa Lỗi - Viết Lại Code Đúng
# python

# Copy code
# # Danh sách đơn hàng ban đầu
# express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]
# print(f"Danh sach ban dau: {express_orders}")

# # 1. Thêm đơn hàng mới vào cuối danh sách
# express_orders.append("GE104")
# print(f"Sau khi them GE104 vao cuoi: {express_orders}")

# # 2. Chèn đơn hàng hỏa tốc vào đầu danh sách
# express_orders.insert(0, "GE100-FAST")
# print(f"Sau khi chen GE100-FAST vao dau: {express_orders}")

# # 3. Sửa mã đơn hàng GE102-WRONG thành GE102-UPDATED
# # GE102-WRONG hien o vi tri index 2
# express_orders[2] = "GE102-UPDATED"
# print(f"Sau khi sua GE102-WRONG thanh GE102-UPDATED: {express_orders}")

# # 4. Xóa đơn hàng bị khách hủy (theo gia tri)
# express_orders.remove("GE103-CANCEL")
# print(f"Sau khi xoa GE103-CANCEL: {express_orders}")

# # 5. Lấy đơn hàng đầu tiên ra để bắt đầu giao
# # LUU Y: Dung pop(0) de lay phan tu dau tien!
# current_order = express_orders.pop(0)
# print(f"Sau khi lay don hang dau tien: {express_orders}")

# # In kết quả cuối cùng
# print("\n" + "=" * 50)
# print("KET QUA CUOI CUNG:")
# print("=" * 50)
# print("Danh sách đơn hàng còn lại:", express_orders)
# print("Đơn hàng đang giao:", current_order)
# Kết Quả Chạy Chương Trình

# Copy code
# Danh sach ban dau: ['GE101', 'GE102-WRONG', 'GE103-CANCEL']
# Sau khi them GE104 vao cuoi: ['GE101', 'GE102-WRONG', 'GE103-CANCEL', 'GE104']
# Sau khi chen GE100-FAST vao dau: ['GE100-FAST', 'GE101', 'GE102-WRONG', 'GE103-CANCEL', 'GE104']
# Sau khi sua GE102-WRONG thanh GE102-UPDATED: ['GE100-FAST', 'GE101', 'GE102-UPDATED', 'GE103-CANCEL', 'GE104']
# Sau khi xoa GE103-CANCEL: ['GE100-FAST', 'GE101', 'GE102-UPDATED', 'GE104']
# Sau khi lay don hang dau tien: ['GE101', 'GE102-UPDATED', 'GE104']

# ==================================================
# KET QUA CUOI CUNG:
# ==================================================
# Danh sách đơn hàng còn lại: ['GE101', 'GE102-UPDATED', 'GE104']
# Đơn hàng đang giao: GE100-FAST
# Tổng Hợp Các Lỗi Và Cách Sửa
# Lỗi Trong Code Cũ

# Nguyên Nhân

# Cách Sửa

# express_orders[1] = "GE102-UPDATED"

# GE102-WRONG ở index 2, không phải 1

# Đổi thành express_orders[2]

# express_orders.pop(3)

# Dùng pop() xóa theo index, không phải giá trị

# Dùng remove("GE103-CANCEL")

# express_orders.pop()

# pop() mặc định lấy phần tử **cuối

# Dùng pop(0) để lấy phần tử **đầu

