def generate_fibonacci_list(n):
    """
    Tạo một list chứa các số Fibonacci nhỏ hơn số nguyên n.
    """
    
    # Kiểm tra điều kiện đầu vào
    try:
        n = int(n)
    except ValueError:
        return "Lỗi: Đầu vào phải là một số nguyên hợp lệ."

    if n <= 0:
        return "Không có số Fibonacci dương nào nhỏ hơn hoặc bằng 0."
        
    # Khởi tạo list Fibonacci
    fib_list = []
    
    # Khởi tạo hai số đầu tiên của dãy Fibonacci
    a, b = 0, 1
    
    # --- Vòng lặp tạo dãy ---
    # Lặp cho đến khi số Fibonacci hiện tại (a) lớn hơn hoặc bằng n
    while a < n:
        # 1. Thêm số Fibonacci hiện tại (a) vào list
        fib_list.append(a)
        
        # 2. Cập nhật hai số tiếp theo trong dãy
        # Số b sẽ trở thành a tiếp theo, và tổng (a+b) sẽ trở thành b tiếp theo
        a, b = b, a + b
        
    return fib_list

# --- PHẦN NHẬP LIỆU VÀ GỌI HÀM ---
print("--- CHƯƠNG TRÌNH TẠO DÃY FIBONACCI ---")

n_input = input("Nhập số nguyên n (giới hạn trên, ví dụ: 50): ")

result = generate_fibonacci_list(n_input)

print("\n--- KẾT QUẢ ---")

if isinstance(result, str):
    # In ra thông báo lỗi (nếu có)
    print(result)
else:
    # In ra list các số Fibonacci
    print(f"Các số Fibonacci nhỏ hơn {n_input} là:")
    print(result)
