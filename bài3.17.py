def sum_of_divisors(k):
    """
    Tính tổng các ước số thực sự (proper divisors) của một số nguyên dương k.
    Ước số thực sự là các ước số khác chính nó (k).
    """
    total = 0
    # Bắt đầu từ 1 (luôn là ước số) đến k/2
    # Vì ước số lớn nhất có thể của k (khác k) không vượt quá k/2
    for i in range(1, int(k/2) + 1):
        if k % i == 0:
            total += i
    return total

def find_abundant_numbers(n):
    """
    Tìm và in ra các số nguyên dương nhỏ hơn n có tổng các ước số lớn hơn chính nó.
    """
    if n <= 1:
        print("Vui lòng nhập n lớn hơn 1.")
        return

    print(f"\n--- CÁC SỐ PHONG PHÚ NHỎ HƠN {n} ---")
    
    found_numbers = []
    
    # Duyệt qua các số nguyên dương từ 1 đến n-1
    for num in range(1, n):
        # 1. Tính tổng các ước số thực sự của num
        sum_div = sum_of_divisors(num)
        
        # 2. Kiểm tra điều kiện: tổng các ước số > chính nó
        if sum_div > num:
            found_numbers.append(num)

    if found_numbers:
        print("Các số là:", found_numbers)
    else:
        print("Không tìm thấy số phong phú nào trong phạm vi này.")


# --- PHẦN NHẬP LIỆU VÀ GỌI HÀM ---
try:
    n_input = int(input("Nhập số nguyên n (ví dụ: 50): "))
    find_abundant_numbers(n_input)
    
except ValueError:
    print("Lỗi: Đầu vào không hợp lệ. Vui lòng nhập một số nguyên.")
