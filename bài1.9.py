# 1. Yêu cầu người dùng nhập vào một chuỗi ký tự
str = input("Enter a String:")

# 2. Khởi tạo một dictionary rỗng để lưu trữ số đếm của các ký tự
dict = {}

# 3. Vòng lặp for duyệt qua từng ký tự (n) trong chuỗi (str)
for n in str:
    
    # Lấy danh sách các khóa (các ký tự đã được đếm) hiện có trong dictionary
    keys = dict.keys()
    
    # 4. Kiểm tra xem ký tự hiện tại (n) đã tồn tại trong dictionary chưa
    if n in keys:
        # Nếu đã tồn tại (ký tự lặp lại), tăng giá trị đếm lên 1
        dict[n] += 1
    else:
        # Nếu chưa tồn tại (ký tự mới), thêm ký tự đó vào dictionary với giá trị đếm là 1
        dict[n] = 1

# 5. In ra dictionary chứa kết quả đếm
print(dict)
