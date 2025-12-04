import math

def Tinh(R):
    """
    Tính chu vi và diện tích hình tròn với bán kính R.
    Kiểm tra R có phải là số dương hợp lệ.
    """
    try:
        # Chuyển đổi R sang kiểu số thực (float)
        R_value = float(R)
        
        # Kiểm tra tính hợp lệ của bán kính (R phải là số dương)
        if R_value <= 0:
            return "Lỗi: Bán kính phải là một số dương (> 0)."
        
        # 1. Tính Chu vi (C = 2 * pi * R)
        chu_vi = 2 * math.pi * R_value
        
        # 2. Tính Diện tích (A = pi * R^2)
        dien_tich = math.pi * (R_value ** 2)
        
        # Trả về kết quả
        return (f"Bán kính R = {R_value}\n"
                f"Chu vi hình tròn (C) = {chu_vi:.2f}\n"
                f"Diện tích hình tròn (A) = {dien_tich:.2f}")

    except ValueError:
        # Xử lý trường hợp người dùng nhập chữ hoặc ký tự không phải số
        return "Lỗi: Đầu vào không hợp lệ. Bán kính phải là một giá trị số."

# --- Phần Nhập liệu và Kiểm tra Hàm ---

print("--- CHƯƠNG TRÌNH TÍNH CHU VI VÀ DIỆN TÍCH HÌNH TRÒN ---")

# Nhận bán kính R từ người dùng
ban_kinh_input = input("Nhập bán kính R: ")

# Gọi hàm Tinh() và in kết quả
ket_qua = Tinh(ban_kinh_input)
print("\n" + ket_qua)

# --- Ví dụ kiểm tra các trường hợp khác ---
# print("\nKiểm tra với R = -5:")
# print(Tinh(-5))

# print("\nKiểm tra với R = 'abc':")
# print(Tinh('abc'))
