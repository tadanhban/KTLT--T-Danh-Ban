# Yêu cầu 14: Sắp xếp các phần tử trong list bằng phương thức ds.sort() và in ra.

# --- BƯỚC 1: NHẬP LIST ---
# Ví dụ người dùng nhập các chữ cái lộn xộn: "c a b d" -> ds = ['c', 'a', 'b', 'd']
ds = input('Nhập list các phần tử cần sắp xếp (ví dụ: c a b d): ').split()

# --- BƯỚC 2: SẮP XẾP ---
# Phương thức .sort() sắp xếp các phần tử TRỰC TIẾP trên list gốc theo thứ tự tăng dần (alphabet/số)
ds.sort() 

# --- BƯỚC 3: IN KẾT QUẢ ---
print("\n--- KẾT QUẢ SAU KHI SẮP XẾP ---")

# In list mới (đã được sắp xếp)
print(f"List đã sắp xếp: {ds}")

# Duyệt qua list ds sau khi sắp xếp và in ra từng phần tử trên một dòng
print("\nCác phần tử sau khi sắp xếp:")
for ch in ds:
    print(ch)
