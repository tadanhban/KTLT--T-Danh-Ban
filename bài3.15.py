# Yêu cầu 15: Nhập chuỗi các từ tiếng Anh, tách thành list và in ra theo thứ tự từ điển.

# 1. Nhập chuỗi từ người dùng và tách thành list các từ
input_string = input("Nhập chuỗi các từ tiếng Anh (cách nhau bằng dấu cách): ")
word_list = input_string.split()

# 2. Sắp xếp list theo thứ tự từ điển (alphabetical order)
# Phương thức .sort() sắp xếp trực tiếp trên list gốc theo thứ tự chữ cái tăng dần (A -> Z).
word_list.sort() 

# 3. In kết quả
print("\n--- CÁC TỪ THEO THỨ TỰ TỪ ĐIỂN ---")
print("Dãy đã sắp xếp (dạng list):", word_list)

print("\nKết quả in từng từ:")
for word in word_list:
    print(f"- {word}")
