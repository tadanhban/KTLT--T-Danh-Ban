# Yêu cầu 8: Nhập một dãy các từ, tìm và in ra từ dài nhất, in ra mọi từ có cùng độ dài đó.

# 1. Nhập dãy các từ và tách thành list
input_string = input("Nhập dãy các từ (cách nhau bằng dấu cách): ")
word_list = input_string.split()

# Khởi tạo biến lưu trữ độ dài tối đa. Khởi tạo bằng 0 hoặc độ dài của từ đầu tiên.
max_length = 0

# Khởi tạo list để lưu trữ tất cả các từ có độ dài tối đa
longest_words = []

# --- 2. Tìm độ dài tối đa ---
# Duyệt qua từng từ trong list để tìm độ dài lớn nhất
for word in word_list:
    word_length = len(word)
    if word_length > max_length:
        max_length = word_length

# --- 3. Lọc các từ có độ dài tối đa ---
# Duyệt lại list một lần nữa để thu thập các từ có độ dài bằng max_length
for word in word_list:
    if len(word) == max_length:
        longest_words.append(word)

# --- 4. In kết quả ---
print("\n--- KẾT QUẢ ---")

if not word_list:
    # Xử lý trường hợp người dùng không nhập gì
    print("Không có từ nào được nhập.")
else:
    print(f"Độ dài từ dài nhất là: {max_length}")
    print("Các từ dài nhất là:")
    
    # In ra các từ dài nhất, mỗi từ trên một dòng
    for lw in longest_words:
        print(f"- {lw}")
