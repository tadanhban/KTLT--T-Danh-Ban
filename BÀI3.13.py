# Yêu cầu 13: Tìm vị trí của chuỗi 'abc' trong list bằng phương thức ds.index('abc').

# --- BƯỚC 1: NHẬP VÀ THÊM PHẦN TỬ ---
# Nhập list từ người dùng (ví dụ: "A B C D")
ds = input('Nhập list (ví dụ: A B C D): ').split()

# Thêm phần tử 'abc' vào list (để đảm bảo có thể tìm thấy)
ds.append('abc') 
print(f"List hiện tại (sau khi thêm 'abc'): {ds}")

# --- BƯỚC 2: TÌM VỊ TRÍ (INDEX) ---
# Sử dụng phương thức .index() để tìm chỉ mục (index) của phần tử 'abc'.
try:
    vi_tri = ds.index('abc') 
    
    # --- BƯỚC 3: IN KẾT QUẢ ---
    print("\n--- KẾT QUẢ TÌM KIẾM ---")
    print(f"Vị trí của chuỗi 'abc' là: {vi_tri}")
    
except ValueError:
    # Xử lý trường hợp không tìm thấy phần tử 'abc' (mặc dù đã thêm vào, nhưng vẫn là phương pháp tốt)
    print("\nLỗi: Không tìm thấy phần tử 'abc' trong list.")
