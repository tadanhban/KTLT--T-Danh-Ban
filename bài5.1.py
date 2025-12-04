# Bài tập 2: Viết hàm sum() tính tổng hai số và trả về kết quả
def sum(a, b):
    """
    Hàm tính tổng hai số a và b, và TRẢ VỀ kết quả.
    """
    # Sử dụng từ khóa 'return' để gửi kết quả tính toán (a + b) ra khỏi hàm
    return a + b

print("--- THỰC THI HÀM SUM CÓ GIÁ TRỊ TRẢ VỀ ---")

# 1. Gọi hàm sum(4, 5) và GÁN giá trị trả về cho biến 'c'
c = sum(4, 5)

# 2. In kết quả thông qua biến 'c'
print(f"Tổng của 4 và 5 = {c}")

# Ví dụ thêm: Trả về kết quả trực tiếp
tong_3_va_7 = sum(3, 7)
print(f"Tổng của 3 và 7 = {tong_3_va_7}")
