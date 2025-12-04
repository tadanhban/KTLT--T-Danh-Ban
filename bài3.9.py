# Yêu cầu 9 (dựa trên hình ảnh): Nhập một list từ bàn phím và in ra list đó.

# 1. Nhận chuỗi từ người dùng và tách thành list
# Ví dụ người dùng nhập: "Python Lap Trinh Co Ban"
# .split() sẽ biến chuỗi thành list: ['Python', 'Lap', 'Trinh', 'Co', 'Ban']
ds = input('Nhap chuoi:').split()

# 2. In ra list vừa nhập
print("\n--- KẾT QUẢ ---")
print("List vừa nhập là:")
print(ds)

# (Tùy chọn) In từng phần tử trên một dòng để dễ đọc hơn
print("\nCác phần tử của list:")
for item in ds:
    print(f"- {item}")
