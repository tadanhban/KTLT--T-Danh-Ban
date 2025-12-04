
def checkValue(n):
    # Sử dụng toán tử % (chia lấy dư) để kiểm tra:
    # Nếu n chia 2 dư 0, tức là n là số chẵn
    if n % 2 == 0:
        print("Đây là một số chẵn")
    # Ngược lại, n là số lẻ
    else:
        print("Đây là một số lẻ")

# --- Các ví dụ kiểm tra ---

# 1. Kiểm tra số 7 (như gợi ý trong đề bài)
print("Kiểm tra số 7:")
checkValue(7)

# 2. Kiểm tra số 10 (số chẵn)
print("\nKiểm tra số 10:")
checkValue(10)

# 3. Kiểm tra số 35 (số lẻ)
print("\nKiểm tra số 35:")
checkValue(35)
