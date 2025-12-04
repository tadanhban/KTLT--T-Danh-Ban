def count_case_letters(sentence):
    """
    Đếm số chữ cái viết hoa và chữ cái viết thường trong một chuỗi (câu) đã nhập.
    """
    
    # Khởi tạo bộ đếm
    uppercase_count = 0
    lowercase_count = 0
    
    # Duyệt qua từng ký tự trong câu
    for char in sentence:
        # 1. Kiểm tra xem ký tự đó có phải là chữ cái viết hoa không
        # Phương thức .isupper() trả về True nếu ký tự là chữ hoa
        if char.isupper():
            uppercase_count += 1
        
        # 2. Kiểm tra xem ký tự đó có phải là chữ cái viết thường không
        # Phương thức .islower() trả về True nếu ký tự là chữ thường
        elif char.islower():
            lowercase_count += 1
            
        # Nếu ký tự là số, ký tự trắng, dấu câu, v.v. thì bỏ qua

    # In kết quả theo định dạng yêu cầu
    print("\n--- KẾT QUẢ ---")
    print(f"Chữ hoa: {uppercase_count}")
    print(f"Chữ thường: {lowercase_count}")


# --- PHẦN NHẬP LIỆU VÀ GỌI HÀM ---

print("--- CHƯƠNG TRÌNH ĐẾM CHỮ HOA VÀ CHỮ THƯỜNG ---")
print("Ví dụ đầu vào: Dai Hoc Vinh")

input_sentence = input("Nhập câu của bạn: ")

count_case_letters(input_sentence)
