def filter_odd_numbers(input_string):
    """
    Lọc và in ra các số lẻ từ chuỗi đầu vào được phân tách bởi dấu phẩy.
    """
    
    # 1. Tách chuỗi đầu vào thành một list các chuỗi số
    string_list = input_string.split(',')
    
    odd_numbers = []
    
    # 2. Duyệt qua từng chuỗi số
    for s_num in string_list:
        # Loại bỏ khoảng trắng thừa và cố gắng chuyển sang số nguyên
        try:
            num = int(s_num.strip())
            
            # 3. Kiểm tra điều kiện: Số lẻ (khi chia cho 2 có số dư là 1 hoặc -1)
            # Dùng toán tử modulo: num % 2 != 0
            if num % 2 != 0:
                # Nếu là số lẻ, thêm số đó vào list kết quả
                # (Chuyển lại về chuỗi để dễ dàng in ra ở Bước 4)
                odd_numbers.append(str(num))
                
        except ValueError:
            # Xử lý trường hợp người dùng nhập ký tự không phải số
            print(f"Cảnh báo: Giá trị '{s_num.strip()}' không phải là số và sẽ bị bỏ qua.")
            
    # 4. In kết quả cuối cùng, nối các số lẻ bằng dấu phẩy
    if odd_numbers:
        print("\n--- ĐẦU RA (Các số lẻ) ---")
        print(','.join(odd_numbers))
    else:
        print("\n--- ĐẦU RA ---")
        print("Không tìm thấy số lẻ nào trong danh sách đã nhập.")

# --- PHẦN NHẬP LIỆU VÀ GỌI HÀM ---

print("--- CHƯƠNG TRÌNH LỌC SỐ LẺ ---")
print("Ví dụ đầu vào: 1,2,3,4,5,6,7,8,9")

input_data = input("Nhập chuỗi các số (phân tách bởi dấu phẩy): ")

filter_odd_numbers(input_data)
