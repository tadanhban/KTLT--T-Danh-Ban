# Biến 'a' toàn cục (Global variable)
a = "Hello Guy!"

def say(a):
    # Biến 'a' cục bộ (Local variable), chỉ tồn tại trong hàm say()
    # Việc gán giá trị mới ở đây không làm thay đổi biến 'a' toàn cục bên ngoài
    a = "Vinh University"
    print(a)

# 1. In biến 'a' toàn cục trước khi gọi hàm (Kết quả: "Hello Guy!")
print(a)

# 2. Gọi hàm say(). Hàm này in ra biến 'a' cục bộ (Kết quả: "Vinh University")
say(a)

# 3. In lại biến 'a' toàn cục sau khi gọi hàm (Kết quả: "Hello Guy!")
print(a)
