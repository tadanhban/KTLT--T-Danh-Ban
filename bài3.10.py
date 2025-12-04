# Yêu cầu 10: Nhập một list, sau đó cắt list để bỏ qua phần tử đầu và cuối, rồi in ra.

# --- BƯỚC 1: NHẬP LIST (Từ Bài 9) ---
# Ví dụ người dùng nhập: "A B C D E" -> ds = ['A', 'B', 'C', 'D', 'E']
ds = input('Nhập list (ví dụ: A B C D E): ').split()

# --- BƯỚC 2: CẮT LIST (SLICING) ---
# ds[1:-1] thực hiện:
# - Bắt đầu từ index 1 (phần tử thứ hai)
# - Kết thúc TRƯỚC index -1 (phần tử cuối cùng)
# Kết quả là list mới bỏ đi phần tử đầu (index 0) và phần tử cuối (index -1).
x = ds[1:-1]

# --- BƯỚC 3: IN KẾT QUẢ ---
print("\n--- KẾT QUẢ CẮT LIST ---")

# In list gốc (để kiểm tra)
print(f"List gốc: {ds}")

# In list đã cắt
print(f"List đã cắt (bỏ đầu và cuối): {x}")

# In từng phần tử của list đã cắt ra màn hình (như code mẫu đã gợi ý)
print("\nCác phần tử đã cắt là:")
for c in x:
    print(c)
