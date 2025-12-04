def count_letters_and_digits(sentence):
    """
    Đếm số chữ cái và số chữ số trong một chuỗi (câu) đã nhập.
    """
    
    # Khởi tạo bộ đếm
    letter_count = 0
    digit_count = 0
    
    # Duyệt qua từng ký tự trong câu
    for char in sentence:
        # Kiểm tra xem ký tự đó có phải là chữ cái (a-z, A-Z) không
        if char.isalpha():
            letter_count += 1
        
        # Kiểm tra xem ký tự đó có phải là chữ số (0-9) không
        elif char.isdigit():
            digit_count += 1
            
        # Nếu ký tự là ký tự trắng, dấu câu, v.v. thì bỏ qua

    # In kết quả theo định dạng yêu cầu
    print("\n--- KẾT QUẢ ---")
    print(f"Số chữ cái là: {letter_count}")
    print(f"Số chữ số là: {digit_count}")


# --- PHẦN NHẬP LIỆU VÀ GỌI HÀM ---

print("--- CHƯƠNG TRÌNH ĐẾM CHỮ CÁI VÀ CHỮ SỐ ---")
print("Ví dụ đầu vào: hello world! 123")

input_sentence = input("Nhập câu của bạn: ")

count_letters_and_digits(input_sentence)
