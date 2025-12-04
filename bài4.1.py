import math

def calculate_robot_distance():
    """
    Theo dõi vị trí của robot dựa trên các lệnh di chuyển 
    và tính khoảng cách Euclidean từ vị trí hiện tại đến (0, 0).
    """
    
    # pos[0] là tọa độ Y (UP/DOWN), pos[1] là tọa độ X (LEFT/RIGHT)
    pos = [0, 0] 
    
    print("--- CHƯƠNG TRÌNH TÍNH KHOẢNG CÁCH ROBOT ---")
    print("Nhập di chuyển (ví dụ: UP 5) hoặc Enter để dừng:")

    while True:
        s = input("Nhập di chuyển: ")
        
        # Điều kiện dừng: nếu chuỗi nhập vào rỗng, thoát khỏi vòng lặp
        if not s:
            break
            
        try:
            # Tách chuỗi thành hướng và số bước
            movement = s.split(" ")
            if len(movement) != 2:
                print("Lỗi: Định dạng không đúng. Vui lòng nhập 'HƯỚNG BƯỚC'.")
                continue
                
            direction = movement[0].upper() # Đảm bảo chữ hoa để so sánh
            steps = int(movement[1])
            
            # Cập nhật tọa độ
            if direction == "UP":
                pos[0] += steps
            elif direction == "DOWN":
                pos[0] -= steps
            elif direction == "LEFT":
                pos[1] -= steps
            elif direction == "RIGHT":
                pos[1] += steps
            else:
                print(f"Lỗi: Hướng di chuyển '{direction}' không hợp lệ.")
                pass
                
        except ValueError:
            print("Lỗi: Số bước phải là số nguyên.")
        except Exception as e:
            print(f"Lỗi không xác định: {e}")

    # Tính toán khoảng cách Euclidean (Distance Formula)
    # distance = sqrt(x^2 + y^2)
    # x = pos[1], y = pos[0]
    distance = math.sqrt(pos[1]**2 + pos[0]**2)
    
    # Làm tròn và chuyển sang số nguyên gần nhất
    # round() làm tròn, int() chuyển sang số nguyên
    final_distance = int(round(distance))
    
    print("\n--- KẾT QUẢ ---")
    print(f"Vị trí cuối cùng (Y, X): ({pos[0]}, {pos[1]})")
    print(f"Khoảng cách (số thực): {distance:.2f}")
    print(f"Khoảng cách (số nguyên gần nhất): {final_distance}")

# --- GỌI HÀM ---
calculate_robot_distance()
