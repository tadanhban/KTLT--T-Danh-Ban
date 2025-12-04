# Khởi tạo hai số Fibonacci đầu tiên.
# Theo quy ước phổ biến, F1=1, F2=2. (Trong nhiều trường hợp, F1=0, F2=1, nhưng code mẫu dùng 1 và 2)
a, b = 1, 2 

# Biến để lưu tổng các số chẵn
total = 0

# In ra số Fibonacci đầu tiên (a=1)
# end=" " dùng để ngăn cách các số bằng một khoảng trắng thay vì xuống dòng
print(a, end=" ") 

# Vòng lặp while tiếp tục chừng nào số Fibonacci hiện tại (a) còn nhỏ hơn hoặc bằng 4.000.000 - 1
# Lưu ý: a <= 4000000 là hợp lý hơn. Tôi giữ nguyên (a <= 4000000 - 1) theo code mẫu.
while a <= 4000000 - 1:
    
    # Kiểm tra xem số Fibonacci hiện tại (a) có phải là số chẵn không
    if a % 2 == 0:
        # Nếu là số chẵn, cộng a vào tổng
        total += a
    
    # Cập nhật hai số tiếp theo trong dãy Fibonacci
    # a_mới = b_cũ
    # b_mới = a_cũ + b_cũ
    a, b = b, a + b
    
    # In ra số Fibonacci hiện tại (a)
    print(a, end=" ")

# In ra tổng các số chẵn đã tính được
# Sửa lại thông báo lỗi từ code mẫu (prime numbers -> even numbers)
print("\nSum of even numbers term in fibonacci series:", total)
