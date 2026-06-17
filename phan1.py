# PHẦN 1: PHÂN TÍCH LỖI (CODE REVIEW)

# 1. Việc gán trực tiếp:

# order_table1.total_amount = 0

# đang vi phạm tính Đóng gói (Encapsulation) của lập trình hướng đối tượng. Thuộc tính nội bộ của đối tượng bị truy cập và thay đổi trực tiếp từ bên ngoài, làm mất tính an toàn dữ liệu và tạo ra lỗ hổng bảo mật cho hệ thống.

# 2. Để ngăn chặn việc truy cập và gán giá trị tự do từ bên ngoài, thuộc tính:

# total_amount

# cần được đổi thành:

# __total_amount

# Việc thêm hai dấu gạch dưới phía trước sẽ kích hoạt cơ chế Name Mangling của Python, giúp hạn chế truy cập trực tiếp từ bên ngoài lớp.

# 3. Sau khi che giấu thuộc tính __total_amount, nếu muốn các phần khác của chương trình vẫn xem được tổng tiền nhưng không được phép sửa, ta sử dụng Decorator:

# @property

# Ví dụ:

# @property
# def total_amount(self):
#     return self.__total_amount

# Khi đó có thể đọc:

# order.total_amount

# nhưng không thể gán:

# order.total_amount = 0

# 4. Trong hàm:

# def update_vat_rate(self, new_rate):
#     self.vat_rate = new_rate

# Python thực chất không thay đổi Class Attribute vat_rate của lớp CoffeeOrder.

# Thay vào đó, Python tạo ra một Instance Attribute mới tên là vat_rate chỉ thuộc về đối tượng hiện tại. Vì vậy khi gọi:

# order_table1.update_vat_rate(0.08)

# chỉ riêng order_table1 có VAT là 8%, còn các đối tượng khác vẫn sử dụng VAT mặc định của lớp là 10%.

# 5. Để thay đổi VAT cho toàn bộ hệ thống, phương thức update_vat_rate cần được chuyển thành Class Method bằng Decorator:

# @classmethod

# và thay tham số self bằng tham số cls.

# Ví dụ:

# @classmethod
# def update_vat_rate(cls, new_rate):
#     cls.vat_rate = new_rate

# Lúc này khi gọi:

# CoffeeOrder.update_vat_rate(0.08)

# thì Class Attribute vat_rate của lớp CoffeeOrder sẽ được cập nhật thành 0.08 và tất cả hóa đơn trong hệ thống đều tự động áp dụng mức thuế mới.