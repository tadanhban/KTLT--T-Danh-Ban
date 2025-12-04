# Sửa đổi từ bài 1: Nhập chuỗi S và in ra từng kí tự ở dạng IN HOA.

s = input('Nhập chuỗi: ')

print("\n--- Các ký tự (IN HOA) ---")

# Duyệt qua từng ký tự trong chuỗi đã nhập
for ch in s:
    # Chuyển đổi ký tự thành dạng IN HOA bằng .upper() trước khi in
    print(ch.upper())
