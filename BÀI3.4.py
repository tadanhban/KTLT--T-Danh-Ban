# Yêu cầu 4: Nhập một danh sách trên một dòng, mỗi phần tử cách nhau bởi dấu cách/tab, 
# sau đó in ra dãy vừa nhập và từng phần tử trên một dòng.

# 1. Nhập chuỗi và tách thành list
# input('Danh sách: ') nhận chuỗi từ người dùng (ví dụ: "apple banana orange")
# .split() tự động tách chuỗi thành các phần tử (list) dựa trên khoảng trắng hoặc tab.
ds = input('Danh sách: ').split()

# 2. In cả list vừa nhập
print("--- Dãy vừa nhập (dạng list) ---")
print(ds)

# 3. In dãy vừa nhập, mỗi phần tử trên một dòng
print("\n--- Từng phần tử trên một dòng ---")
for so in ds:
    print(so)
