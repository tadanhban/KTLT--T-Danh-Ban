# Yêu cầu 11: Thêm phần tử 'abc' vào list vừa nhập và in ra nội dung list mới.

# --- BƯỚC 1: NHẬP LIST (Từ Bài 9) ---
# Ví dụ người dùng nhập: "mot hai ba" -> ds = ['mot', 'hai', 'ba']
ds = input('Nhập list (ví dụ: mot hai ba): ').split()

# --- BƯỚC 2: THÊM PHẦN TỬ ---
# Sử dụng phương thức .append() để thêm phần tử 'abc' vào cuối list ds
ds.append('abc') 

# --- BƯỚC 3: IN KẾT QUẢ ---
print("\n--- KẾT QUẢ THÊM PHẦN TỬ ---")

# Duyệt qua list ds sau khi đã thêm phần tử và in ra từng phần tử trên một dòng
for ch in ds:
    print(ch)
