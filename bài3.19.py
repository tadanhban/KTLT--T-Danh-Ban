def sieve_of_eratosthenes(limit):
    """
    Sử dụng Sàng Eratosthenes để tạo danh sách các số nguyên tố nhỏ hơn 'limit'.
    """
    # Khởi tạo một mảng Boolean (list) đánh dấu các số (True = Có thể là SNT, False = Không phải SNT)
    # Kích thước mảng là limit + 1
    is_prime = [True] * (limit + 1)
    
    # 0 và 1 không phải là số nguyên tố
    is_prime[0] = is_prime[1] = False
    
    # Bắt đầu duyệt từ số nguyên tố đầu tiên là 2
    # Chỉ cần duyệt đến căn bậc hai của limit
    for p in range(2, int(limit**0.5) + 1):
        # Nếu is_prime[p] vẫn là True, thì p là số nguyên tố
        if is_prime[p]:
            # Đánh dấu tất cả các bội số của p là HỢP SỐ (False)
            # Bắt đầu từ p*p, vì các bội số nhỏ hơn đã bị loại bỏ bởi các số nguyên tố nhỏ hơn
            for i in range(p * p, limit + 1, p):
                is_prime[i] = False

    # Thu thập tất cả các chỉ số (số) có giá trị True
    primes = [i for i, is_p in enumerate(is_prime) if is_p]
    
    return primes

# --- PHẦN GỌI HÀM VÀ TẠO TUPLE P ---

LIMIT = 1000000  # Giới hạn là 1 triệu (1,000,000)

print(f"--- BẮT ĐẦU TÌM CÁC SỐ NGUYÊN TỐ NHỎ HƠN {LIMIT:,} ---")

# 1. Tìm các số nguyên tố (dưới dạng list)
prime_list = sieve_of_eratosthenes(LIMIT - 1) # Trừ 1 để đảm bảo nhỏ hơn 1 triệu

# 2. Chuyển đổi list thành tuple P
P = tuple(prime_list)

# --- IN KẾT QUẢ (Chỉ in một phần) ---

print("\n--- KẾT QUẢ ---")
print(f"Tổng số số nguyên tố tìm được: {len(P):,}")
print("Các số nguyên tố đầu tiên trong Tuple P:")
print(P[:10])  # In 10 số đầu tiên để kiểm tra

print("\nCác số nguyên tố cuối cùng trong Tuple P:")
print(P[-10:]) # In 10 số cuối cùng
