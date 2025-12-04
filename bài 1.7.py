# 1. Yêu cầu người dùng nhập vào số nguyên n
n = int(input("Nhập vào một số:"))

# 2. Khởi tạo một dictionary rỗng
d = dict()

# 3. Sử dụng vòng lặp for để duyệt qua các số nguyên i từ 1 đến n
# range(1, n+1) bao gồm 1 và dừng lại trước n+1 (tức là bao gồm n)
for i in range(1, n + 1):
    
    # 4. Tính bình phương của i (i * i) và thêm cặp (key:value) vào dictionary d
    # i là khóa (key) và i * i là giá trị (value)
    d[i] = i * i

# 5. In ra dictionary đã tạo
print(d)
