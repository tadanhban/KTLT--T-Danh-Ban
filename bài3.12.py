# Yêu cầu 12: Bỏ phần tử '123' khỏi list và in ra nội dung list mới.

# --- BƯỚC 1: NHẬP LIST (Cần đảm bảo list có thể chứa '123' để xóa) ---
# Ví dụ người dùng nhập: "A B C 123 D E" -> ds = ['A', 'B', 'C', '123', 'D', 'E']
ds = input('Nhập list (ví dụ: A B C 123 D): ').split()

# --- BƯỚC 2: BỎ PHẦN TỬ ---
# Sử dụng phương thức .remove() để loại bỏ phần tử CÓ GIÁ TRỊ LÀ '123' khỏi list.
# Lưu ý: Nếu '123' không tồn tại trong list, chương trình sẽ báo lỗi ValueError.
try:
    ds.remove('123') 
    
    # --- BƯỚC 3: IN KẾT QUẢ ---
    print("\n--- KẾT QUẢ SAU KHI XÓA ---")
    
    # In ra list mới
    print(f"List mới: {ds}")
    
    # In từng phần tử trên một dòng theo yêu cầu code mẫu
    print("\nCác phần tử còn lại là:")
    for ch in ds:
        print(ch)
        
except ValueError:
    # Xử lý trường hợp không tìm thấy phần tử '123'
    print("\nLỗi: Không tìm thấy phần tử '123' trong list để xóa.")
    print(f"List gốc vẫn là: {ds}")
