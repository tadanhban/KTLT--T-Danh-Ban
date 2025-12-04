import math

def is_prime(n):
    """
    Kiểm tra xem một số nguyên dương n có phải là số nguyên tố hay không.
    Số nguyên tố là số lớn hơn 1 và chỉ chia hết cho 1 và chính nó.
    """
    
    # 1. Số nguyên tố phải lớn hơn 1
    if n <= 1:
        return False
    
    # 2. Bắt đầu kiểm tra từ 2 đến căn bậc hai của n
    # Nếu n có ước số, chắc chắn ước đó phải nằm trong khoảng từ 2 đến sqrt(n)
    # math.isqrt(n) trả về phần nguyên của căn bậc hai
    for i in range(2, math.isqrt(n) + 1):
        # Nếu n chia hết cho bất kỳ số nào trong khoảng này, nó không phải số nguyên tố
        if n % i == 0:
            return False
            
    # Nếu vòng lặp hoàn thành mà không tìm thấy ước số, đó là số nguyên tố
    return True

# --- Phần Nhập liệu và Kiểm tra ---

print("--- CHƯƠNG TRÌNH KIỂM TRA SỐ NGUYÊN TỐ ---")

try:
    # Nhận số nguyên dương từ người dùng
    num_input = int(input("Nhập một số nguyên dương: "))
    
    if num_input < 0:
        print("Vui lòng chỉ nhập số nguyên dương.")
    else:
        # Gọi hàm kiểm tra
        if is_prime(num_input):
            print(f"{num_input} là SỐ NGUYÊN TỐ.")
        else:
            print(f"{num_input} KHÔNG phải là số nguyên tố.")
            
except ValueError:
    print("Lỗi: Đầu vào không hợp lệ. Vui lòng chỉ nhập số nguyên.")
