import math

# Khởi tạo vị trí ban đầu của Robot tại (0, 0)
# pos[0] là trục y (UP/DOWN), pos[1] là trục x (LEFT/RIGHT)
pos = [0, 0]

# Vòng lặp vô hạn để nhập dữ liệu từ người dùng
while True:
    # Nhập dữ liệu di chuyển (ví dụ: "UP 5")
    s = input("Nhập di chuyển (ví dụ: UP 5) hoặc Enter để dừng: ")
    
    # Nếu người dùng chỉ nhấn Enter (chuỗi rỗng), thoát khỏi vòng lặp
    if not s:
        break
    
    try:
        # Tách chuỗi nhập vào thành hướng và số bước
        movement = s.split(" ")
        direction = movement[0].upper() # Lấy hướng, chuyển thành chữ hoa
        steps = int(movement[1])       # Lấy số bước, chuyển thành số nguyên
        
        # Cập nhật vị trí pos dựa trên hướng di chuyển
        if direction == "UP":
            pos[0] += steps
        elif direction == "DOWN":
            pos[0] -= steps
        elif direction == "LEFT":
            pos[1] -= steps
        elif direction == "RIGHT":
            pos[1] += steps
        # Nếu nhập hướng không hợp lệ, bỏ qua
        else:
            print("Hướng di chuyển không hợp lệ.")
            pass
            
    except IndexError:
        print("Lỗi định dạng. Vui lòng nhập theo cú pháp: HƯỚNG SỐ_BƯỚC.")
    except ValueError:
        print("Lỗi định dạng. Số bước phải là số nguyên.")

# --- Tính toán khoảng cách cuối cùng ---

# Công thức khoảng cách Euclid (D): D = sqrt((x2 - x1)^2 + (y2 - y1)^2)
# Điểm ban đầu (x1, y1) = (0, 0). Điểm cuối (x2, y2) = (pos[1], pos[0])
# Công thức trở thành: D = sqrt(pos[1]**2 + pos[0]**2)

distance = math.sqrt(pos[1]**2 + pos[0]**2)

# Yêu cầu: Nếu khoảng cách là số thập phân, in số nguyên gần nhất.
# Dùng round() để làm tròn đến số nguyên gần nhất, sau đó dùng int() để chuyển thành kiểu số nguyên.
final_distance = int(round(distance))

# In ra kết quả cuối cùng
print("\n--- KẾT QUẢ ---")
print(f"Vị trí cuối cùng (y, x): ({pos[0]}, {pos[1]})")
print(f"Khoảng cách từ điểm đầu (0, 0): {final_distance}")
