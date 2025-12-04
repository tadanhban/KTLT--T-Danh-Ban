 # Yêu cầu 7: Nhập một chuỗi, loại bỏ tất cả các chữ số và in chuỗi mới.

# Nhận chuỗi từ người dùng
original_string = input("Nhập chuỗi (có thể bao gồm chữ, ký tự và số): ")

# Khởi tạo một chuỗi rỗng để lưu trữ các ký tự không phải là chữ số
new_string = ""

# Duyệt qua từng ký tự trong chuỗi gốc
for char in original_string:
    # Phương thức .isdigit() kiểm tra xem ký tự đó có phải là chữ số ('0'-'9') hay không.
    # Nếu KHÔNG phải là chữ số (not char.isdigit()), thì thêm ký tự đó vào chuỗi mới.
    if not char.isdigit():
        new_string += char

# In chuỗi mới sau khi đã loại bỏ các chữ số
print("\n--- KẾT QUẢ ---")
print("Chuỗi gốc:", original_string)
print("Chuỗi mới (đã loại bỏ chữ số):", new_string)
