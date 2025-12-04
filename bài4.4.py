# Biến 'a' này là biến TOÀN CỤC (Global variable)
a = "Hello Guy!"

def say(a):
    # Biến 'a' ở đây là tham số của hàm, nó là biến CỤC BỘ (Local variable).
    # Biến 'a' CỤC BỘ này CHỈ tồn tại trong hàm say()
    
    # Gán giá trị mới cho biến 'a' CỤC BỘ (tham số)
    a = "Vinh University"
    
    # In biến 'a' CỤC BỘ
    print(a)

# 1. Gọi hàm say() với biến 'a' TOÀN CỤC
# Biến 'a' TOÀN CỤC được sao chép giá trị vào biến 'a' CỤC BỘ.
say(a) 

# 2. In biến 'a' TOÀN CỤC
# Biến 'a' TOÀN CỤC không bị thay đổi bởi hàm say().
print(a)
