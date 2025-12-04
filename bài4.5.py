# Biến 'a' này là biến TOÀN CỤC (Global variable)
a = "Hello Guy!"

def say():
    # Từ khóa 'global a' cho phép hàm say() TRUY CẬP và THAY ĐỔI
    # trực tiếp biến 'a' TOÀN CỤC đã được định nghĩa bên ngoài hàm.
    global a 
    
    # Gán giá trị mới cho biến 'a' TOÀN CỤC
    a = "Vinh University"
    
    # In biến 'a' TOÀN CỤC đã được thay đổi
    print(a)

# 1. Gọi hàm say()
# Hàm này thay đổi biến 'a' TOÀN CỤC
say() 

# 2. In biến 'a' TOÀN CỤC lần thứ hai
# Giá trị của biến 'a' TOÀN CỤC đã bị thay đổi vĩnh viễn
print(a)
