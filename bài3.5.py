# Yêu cầu 5: Nhập một danh sách các từ và in ra theo thứ tự ngược lại.

ds = input('Danh sách: ').split()

# 1. Đảo ngược thứ tự của list ds
# Có 2 cách phổ biến:
# Cách 1 (Tạo list mới): su_nguoc = ds[::-1]
# Cách 2 (Thay đổi list gốc, in ra từng phần tử):
ds.reverse() 

print("\n--- Các từ theo thứ tự ngược lại ---")

# 2. In ra từng phần tử trong list đã đảo ngược
# Sử dụng ' '.join(ds) để nối các phần tử lại bằng dấu cách, in trên một dòng
print(' '.join(ds))

# Hoặc nếu muốn in từng từ trên một dòng:
# for tu in ds:
#     print(tu)
