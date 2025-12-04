def print_pascals_triangle(n):
    """
    In ra n dòng đầu tiên của Tam giác Pascal.
    """
    try:
        n = int(n)
    except ValueError:
        print("Lỗi: Đầu vào phải là một số nguyên hợp lệ.")
        return

    if n <= 0:
        print("Vui lòng nhập n là một số nguyên dương (> 0).")
        return

    print(f"\n--- {n} DÒNG ĐẦU TIÊN CỦA TAM GIÁC PASCAL ---")

    # Khởi tạo dòng đầu tiên của tam giác Pascal
    row = [1]
    
    # In n dòng
    for i in range(n):
        # 1. In dòng hiện tại (row)
        # In các số ra, cách nhau bởi dấu cách
        print(' '.join(map(str, row))) 
        
        # 2. Chuẩn bị dòng tiếp theo (next_row)
        next_row = [1]  # Dòng tiếp theo luôn bắt đầu bằng 1
        
        # Tính toán các phần tử ở giữa
        # Duyệt qua các phần tử của dòng hiện tại (trừ phần tử cuối)
        for j in range(len(row) - 1):
            # Phần tử tiếp theo = Tổng của hai phần tử kề nhau ở dòng hiện tại
            # next_row[j] = row[j] + row[j+1]
            next_element = row[j] + row[j+1]
            next_row.append(next_element)
            
        next_row.append(1) # Dòng tiếp theo luôn kết thúc bằng 1
        
        # 3. Cập nhật dòng hiện tại cho vòng lặp tiếp theo
        row = next_row

# --- PHẦN NHẬP LIỆU VÀ GỌI HÀM ---
n_input = input("Nhập số nguyên n (số dòng muốn in, ví dụ: 5): ")
print_pascals_triangle(n_input)
