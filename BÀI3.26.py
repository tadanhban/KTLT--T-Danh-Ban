def calculate_bank_balance():
    """
    Tính số dư thực của tài khoản ngân hàng dựa trên nhật ký giao dịch (D/W).
    """
    
    # Khởi tạo số dư ban đầu
    balance = 0
    
    print("--- CHƯƠNG TRÌNH TÍNH SỐ DƯ TÀI KHOẢN ---")
    print("Nhập nhật ký giao dịch theo định dạng 'D số_tiền' hoặc 'W số_tiền'.")
    print("Nhấn Enter (dòng trống) để kết thúc nhập liệu và xem kết quả.")
    
    # Vòng lặp vô hạn để nhận đầu vào liên tục
    while True:
        # Nhận đầu vào từ giao diện điều khiển
        transaction_input = input("Nhập giao dịch: ")
        
        # Kiểm tra điều kiện dừng: nếu chuỗi nhập vào rỗng, thoát khỏi vòng lặp
        if not transaction_input:
            break
            
        try:
            # Tách chuỗi thành loại giao dịch và số tiền
            parts = transaction_input.split()
            
            # Đảm bảo có đúng 2 phần
            if len(parts) != 2:
                print("Lỗi: Định dạng không đúng. Vui lòng nhập 'D/W số_tiền'.")
                continue
            
            # Lấy loại giao dịch và số tiền
            transaction_type = parts[0].upper() # Đảm bảo chữ hoa để so sánh
            amount = int(parts[1])
            
            if amount < 0:
                 print("Lỗi: Số tiền giao dịch phải là số dương.")
                 continue

            # Xử lý giao dịch
            if transaction_type == 'D': # Deposit (Tiền gửi) -> Cộng vào số dư
                balance += amount
            elif transaction_type == 'W': # Withdraw (Tiền rút) -> Trừ khỏi số dư
                balance -= amount
            else:
                print(f"Lỗi: Loại giao dịch '{transaction_type}' không hợp lệ. Chỉ chấp nhận D hoặc W.")

        except ValueError:
            # Xử lý trường hợp số tiền không phải là số
            print("Lỗi: Số tiền giao dịch phải là một giá trị số nguyên.")
        except Exception as e:
            # Xử lý các lỗi khác
            print(f"Lỗi không xác định: {e}")

    # In kết quả cuối cùng
    print("\n--- KẾT QUẢ SỐ DƯ ---")
    print(balance)

# --- GỌI HÀM ---
calculate_bank_balance()
