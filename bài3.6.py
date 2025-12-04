# Nhận chuỗi tên người dùng nhập vào
full_name = input("Nhập Họ và Tên (ví dụ: Tạ Danh Ban): ")

# 1. Tách chuỗi tên thành một danh sách các từ (Họ, Tên đệm, Tên)
# .split() sẽ tự động tách các từ dựa trên dấu cách.
name_parts = full_name.split()

# Kiểm tra để đảm bảo có ít nhất Họ và Tên (2 từ)
if len(name_parts) < 2:
    print("Lỗi: Vui lòng nhập ít nhất Họ và Tên.")
else:
    # 2. Tên riêng (Tên) là phần tử cuối cùng trong danh sách
    ten_rieng = name_parts[-1]
    
    # 3. Phần Họ (và Tên đệm) là tất cả các phần tử ngoại trừ phần tử cuối cùng.
    # Chúng ta dùng slicing [:-1] để lấy tất cả các phần tử trừ phần tử cuối.
    # Sau đó dùng ' '.join(...) để nối lại bằng dấu cách.
    ho = ' '.join(name_parts[:-1])
    
    # 4. In ra kết quả
    print("\n--- KẾT QUẢ TÁCH TÊN ---")
    print(f"Họ và Tên đệm: {ho}")
    print(f"Tên riêng: {ten_rieng}")
