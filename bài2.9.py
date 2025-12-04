""" Program make a simple calculator that can add, subtract, multiply and 
divide using functions"""

# --- Định nghĩa các hàm toán học ---

# Hàm cộng hai số
def add(x, y):
    return x + y

# Hàm trừ hai số
def subtract(x, y):
    return x - y

# Hàm nhân hai số
def multiply(x, y):
    return x * y

# Hàm chia hai số (Bổ sung xử lý lỗi chia cho 0)
def divide(x, y):
    if y == 0:
        return "Lỗi: Không thể chia cho 0"
    return x / y

# --- Phần giao diện người dùng và xử lý phép tính ---

print("Select operation.")
print("1.Add")
print("2.Subtract")
print("3.Multiply")
print("4.Divide")

# Nhận lựa chọn và số từ người dùng
try:
    choice = input("Enter choice(1/2/3/4):")
    num1 = float(input("Enter first number: ")) # Dùng float để hỗ trợ số thập phân
    num2 = float(input("Enter second number: "))

    # Thực hiện phép toán dựa trên lựa chọn
    if choice == '1':
        result = add(num1, num2)
        print(f"{num1} + {num2} = {result}")

    elif choice == '2':
        result = subtract(num1, num2)
        print(f"{num1} - {num2} = {result}")

    elif choice == '3':
        result = multiply(num1, num2)
        print(f"{num1} * {num2} = {result}")

    elif choice == '4':
        result = divide(num1, num2)
        print(f"{num1} / {num2} = {result}")
        
    else:
        print("Invalid input")

except ValueError:
    print("Lỗi: Đầu vào không hợp lệ. Vui lòng chỉ nhập số cho các giá trị.")
