# Yêu cầu 16: Nhập chuỗi các số nhị phân nối nhau bằng dấu phẩy, in ra các giá trị đó.

# 1. Nhận chuỗi từ người dùng
input_string = input("Nhập chuỗi các số nhị phân (cách nhau bởi dấu phẩy, ví dụ: 101,1101,001): ")

# 2. Tách chuỗi thành một list các giá trị dựa trên dấu phẩy (',')
# .split(',') sẽ chia chuỗi thành các phần tử tại mỗi vị trí dấu phẩy.
binary_list = input_string.split(',')

# 3. In kết quả
print("\n--- CÁC GIÁ TRỊ NHỊ PHÂN ĐÃ NHẬP ---")

# Duyệt qua list và in ra từng giá trị
for binary_value in binary_list:
    # Phương thức .strip() loại bỏ khoảng trắng thừa (nếu có) xung quanh giá trị
    print(binary_value.strip())

# Tùy chọn: In ra list đã xử lý
print("\nDạng list:", [val.strip() for val in binary_list])
