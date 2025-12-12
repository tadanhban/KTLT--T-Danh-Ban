import cmath # Thư viện cmath (complex math) dùng để xử lý nghiệm phức
import math # dùng để xử lý 2 nghiệm

print("--- GIẢI PHƯƠNG TRÌNH BẬC HAI: ax^2 + bx + c = 0 ---")

# 1. Nhập các hệ số a, b, c
try:
    a = float(input("Nhập hệ số a: "))
    b = float(input("Nhập hệ số b: "))
    c = float(input("Nhập hệ số c: "))
except ValueError:
    print("Lỗi: Hệ số phải là số (nguyên hoặc thập phân).")
    exit()

# 2. Xử lý trường hợp đặc biệt: Phương trình bậc nhất (a = 0)
if a == 0:
    print("Đây là phương trình bậc nhất: bx + c = 0")
    if b == 0:
        if c == 0:
            print("Phương trình vô số nghiệm.")
        else:
            print("Phương trình vô nghiệm.")
    else:
        x = -c / b
        print(f"Phương trình có 1 nghiệm: x = {x}")
        
# 3. Xử lý trường hợp tổng quát: Phương trình bậc hai (a != 0)
else:
    # Tính Delta (biệt thức)
    delta = b**2 - 4*a*c
    
    # 3a. Delta > 0: Hai nghiệm thực phân biệt
    if delta > 0:
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        print(f"Phương trình có 2 nghiệm thực phân biệt:")
        print(f"x1 = {x1}")
        print(f"x2 = {x2}")
        
    # 3b. Delta = 0: Một nghiệm kép
    elif delta == 0:
        x = -b / (2*a)
        print(f"Phương trình có nghiệm kép: x1 = x2 = {x}")
        
    # 3c. Delta < 0: Hai nghiệm phức
    else:
        # Sử dụng cmath.sqrt để tính căn bậc hai của số âm (i)
        can_delta = cmath.sqrt(delta)
        x1 = (-b + can_delta) / (2*a)
        x2 = (-b - can_delta) / (2*a)
        print(f"Phương trình có 2 nghiệm phức:")
        print(f"x1 = {x1}")
        print(f"x2 = {x2}")

