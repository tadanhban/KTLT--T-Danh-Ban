# Khởi tạo một danh sách rỗng để lưu trữ các số tìm được
j = []

# Vòng lặp for duyệt qua tất cả các số từ 2000 đến 3200 (tính cả 3200)
# range(begin, end) sẽ chạy từ begin đến end - 1. Để bao gồm 3200, ta dùng 3201.
for i in range(2000, 3201):
    
    # Kiểm tra điều kiện:
    # 1. i chia hết cho 7 (số dư bằng 0: i % 7 == 0)
    # 2. i KHÔNG chia hết cho 5 (số dư khác 0: i % 5 != 0)
    if (i % 7 == 0) and (i % 5 != 0):
        
        # Nếu thỏa mãn cả hai điều kiện, thêm số đó vào danh sách j.
        # Phải chuyển số i (kiểu int) thành chuỗi (kiểu str) trước khi thêm.
        j.append(str(i))

# In ra kết quả:
# Sử dụng phương thức join() để nối tất cả các phần tử trong danh sách j
# thành một chuỗi duy nhất, với dấu phẩy và khoảng trắng (', ') làm ký tự phân cách.
print(', '.join(j))
