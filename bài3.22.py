def find_all_even_digit_numbers(start, end):
    """
    Tìm tất cả các số trong đoạn [start, end] mà tất cả các chữ số đều là số chẵn.
    """
    even_digit_numbers = []
    
    # Duyệt qua các số từ start đến end (bao gồm cả end)
    for num in range(start, end + 1):
        
        # Giả định ban đầu: tất cả các chữ số đều là số chẵn
        all_even = True
        
        # Chuyển số sang chuỗi để dễ dàng truy cập từng chữ số
        s = str(num)
        
        # Duyệt qua từng chữ số trong chuỗi
        for digit_char in s:
            # Chuyển chữ số từ ký tự ('0'-'9') sang số nguyên (0-9)
            digit = int(digit_char)
            
            # Kiểm tra xem chữ số có phải là số lẻ hay không
            # Nếu chữ số % 2 != 0, tức là số lẻ
            if digit % 2 != 0:
                all_even = False
                # Nếu tìm thấy một chữ số lẻ, dừng kiểm tra số hiện tại
                break
        
        # Nếu sau khi duyệt hết, cờ all_even vẫn là True, thì số đó thỏa mãn
        if all_even:
            even_digit_numbers.append(s)

    # Nối các số tìm được thành chuỗi, cách nhau bởi dấu phẩy
    return ','.join(even_digit_numbers)

# --- PHẦN GỌI HÀM ---
START_LIMIT = 1000
END_LIMIT = 3000

result_string = find_all_even_digit_numbers(START_LIMIT, END_LIMIT)

print(f"--- KẾT QUẢ TÌM SỐ CHỮ SỐ CHẴN TRONG [{START_LIMIT}, {END_LIMIT}] ---")
print("Các số tìm được là:")
print(result_string)
