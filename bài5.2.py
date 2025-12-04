def checkValue(n):
    """
    Hàm kiểm tra xem một số nguyên n là số chẵn hay số lẻ
    và in ra kết quả tương ứng.
    """
    
    # Gợi ý: Sử dụng toán tử % (chia lấy dư)
    # Nếu n % 2 == 0, số đó là số chẵn
    if n % 2 == 0:
        print("Đây là một số chẵn")
    # Ngược lại, số đó là số lẻ
    else:
        print("Đây là một số lẻ")

# --- PHẦN KIỂM TRA HÀM ---

print("--- KIỂM TRA SỐ CHẴN/LẺ ---")

# Kiểm tra với số lẻ (theo code mẫu: 7)
print("Kiểm tra với số 7:")
checkValue(7)

# Kiểm tra với số chẵn (ví dụ: 10)
print("\nKiểm tra với số 10:")
checkValue(10)

# Kiểm tra với số 0
print("\nKiểm tra với số 0:")
checkValue(0)
