import re

# Khởi tạo danh sách rỗng để lưu trữ các mật khẩu hợp lệ
value = []

# Nhập chuỗi mật khẩu, tách chuỗi đó thành danh sách các mật khẩu riêng biệt (phân tách bởi dấu phẩy)
items = [x for x in input("Nhập mật khẩu (cách nhau bởi dấu phẩy):").split(',')]

# Vòng lặp duyệt qua từng mật khẩu (p) trong danh sách items
for p in items:
    # 1. Kiểm tra điều kiện về độ dài: tối thiểu 6, tối đa 12
    if len(p) < 6 or len(p) > 12:
        continue
    
    # 2. Kiểm tra ít nhất 1 chữ cái thường [a-z]
    if not re.search("[a-z]", p):
        continue
        
    # 3. Kiểm tra ít nhất 1 số [0-9]
    elif not re.search("[0-9]", p):
        continue
        
    # 4. Kiểm tra ít nhất 1 chữ cái hoa [A-Z]
    elif not re.search("[A-Z]", p):
        continue
        
    # 5. Kiểm tra ít nhất 1 ký tự đặc biệt trong [$ # @]
    elif not re.search("[$#@]", p):
        continue
        
    # 6. KIỂM TRA KHÔNG CÓ KHOẢNG TRẮNG
    # SỬ DỤNG R-STRING: r"\s" để khắc phục cảnh báo SyntaxWarning
    elif re.search(r"\s", p):
        continue # Nếu tìm thấy khoảng trắng, bỏ qua (không hợp lệ)
        
    # Nếu vượt qua tất cả các kiểm tra, mật khẩu hợp lệ
    else:
        # Thêm mật khẩu hợp lệ vào danh sách value
        value.append(p)

# In ra các mật khẩu hợp lệ, cách nhau bằng dấu phẩy
print(",".join(value))
