def get_sum(*num):
    """
    Hàm tính tổng các tham số được truyền vào.
    
    Tham số *num cho phép hàm chấp nhận một số lượng tham số bất kỳ (không giới hạn).
    Tất cả các tham số này được đóng gói thành một tuple có tên là 'num'.
    """
    tmp = 0
    
    # Duyệt qua các tham số (lúc này là các phần tử trong tuple 'num')
    # Ví dụ: nếu gọi get_sum(1, 2, 3, 4, 5), thì num là tuple (1, 2, 3, 4, 5)
    for i in num:
        tmp += i
        
    return tmp

# Gọi hàm với 5 tham số
result = get_sum(1, 2, 3, 4, 5)
print("--- KẾT QUẢ ---")
print(f"Tổng của (1, 2, 3, 4, 5) là: {result}")

# Ví dụ thêm: Gọi hàm với số lượng tham số khác
result2 = get_sum(10, 20, 30)
print(f"Tổng của (10, 20, 30) là: {result2}")
