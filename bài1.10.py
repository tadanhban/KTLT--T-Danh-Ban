# 1. Khởi tạo một chuỗi ký tự
a = "hi i am python programmer"

# 2. Sử dụng phương thức split() để tách chuỗi a thành một danh sách (list) các từ.
# Theo mặc định, split() tách chuỗi dựa trên khoảng trắng.
b = a.split()

# 3. In ra danh sách các từ đã tách
print(b)

# 4. Sử dụng phương thức join() để nhập (nối) các phần tử trong danh sách b thành một chuỗi mới.
# Chuỗi " " (khoảng trắng) được dùng làm ký tự phân cách giữa các phần tử.
c = " ".join(b)

# 5. In ra chuỗi mới đã được nối
print(c)
