def filter_divisible_by_five(input_string):
    """
    Chấp nhận chuỗi các số nhị phân 4 chữ số, lọc ra các số chia hết cho 5 
    và in chúng ra màn hình, phân tách bởi dấu phẩy.
    """
    
    # 1. Tách chuỗi đầu vào thành một list các số nhị phân
    binary_list = input_string.split(',')
    
    result_list = []
    
    # 2. Duyệt qua từng số nhị phân
    for binary_num in binary_list:
        # Loại bỏ khoảng trắng thừa
        binary_num = binary_num.strip()
        
        # Bỏ qua nếu chuỗi không đúng 4 chữ số (hoặc rỗng)
        if len(binary_num) != 4:
            print(f"Cảnh báo: '{binary_num}' không phải số nhị phân 4 chữ số và sẽ bị bỏ qua.")
            continue
            
        try:
            # 3. Chuyển đổi nhị phân (cơ số 2) sang thập phân (cơ số 10)
            # int(string, base)
            decimal_num = int(binary_num, 2)
            
            # 4. Kiểm tra điều kiện: số thập phân chia hết cho 5 (dư 0)
            if decimal_num % 5 == 0:
                # Nếu chia hết, thêm số nhị phân gốc vào list kết quả
                result_list.append(binary_num)
                
        except ValueError:
            # Xử lý trường hợp chuỗi nhị phân không hợp lệ (ví dụ: chứa chữ cái)
            print(f"Cảnh báo: '{binary_num}' không phải là số nhị phân hợp lệ và sẽ bị bỏ qua.")
            
    # 5. In kết quả cuối cùng, nối các phần tử bằng dấu phẩy
    if result_list:
        print("\n--- ĐẦU RA ---")
        print(','.join(result_list))
    else:
        print("\n--- ĐẦU RA ---")
        print("Không có số nhị phân nào chia hết cho 5 được tìm thấy.")

# --- PHẦN NHẬP LIỆU VÀ GỌI HÀM ---
print("--- CHƯƠNG TRÌNH KIỂM TRA SỐ NHỊ PHÂN CHIA HẾT CHO 5 ---")
print("Ví dụ đầu vào: 0100,0011,1010,1001")

input_data = input("Nhập chuỗi các số nhị phân 4 chữ số (phân tách bởi dấu phẩy): ")

filter_divisible_by_five(input_data)
