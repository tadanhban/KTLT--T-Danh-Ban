# Biến 'a' toàn cục (Global variable)
a = "Hello Guy!"

def say():
    # Sử dụng từ khóa 'global a' để thông báo rằng
    # chúng ta muốn thay đổi biến 'a' toàn cục bên ngoài hàm
    global a
    
    # Gán giá trị mới cho biến 'a' toàn cục
    a = "Vinh University"
    
    # In ra giá trị của 'a' đã bị thay đổi
    print(a)

# 1. In biến 'a' toàn cục trước khi gọi hàm (Kết quả: "Hello Guy!")
print(a)

# 2. Gọi hàm say(). Hàm này thay đổi biến 'a' toàn cục và in ra giá trị mới
say()

# 3. In lại biến 'a' toàn cục sau khi gọi hàm.
# Biến 'a' toàn cục ĐÃ BỊ THAY ĐỔI
print(a)
