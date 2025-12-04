# 1. Nhập số tự nhiên n từ người dùng
n = int(input("Enter A Number--->"))

# 2. Bắt đầu vòng lặp: lặp lại chừng nào n còn lớn hơn hoặc bằng 0
while n >= 0:
    # 3. In ra giá trị hiện tại của n
    # print() tự động xuống dòng sau mỗi lần in
    print(n)
    
    # 4. Giảm giá trị của n đi 1 (n = n - 1)
    n = n - 1

# Khi n trở thành -1, điều kiện while (n >= 0) sai, vòng lặp kết thúc
