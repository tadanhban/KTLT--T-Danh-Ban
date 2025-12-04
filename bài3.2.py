5# Yêu cầu: Nhập chuỗi S và in ra từng kí tự, bỏ qua các kí tự "không nhìn thấy" (space, tab).

s = input('Nhập chuỗi: ')

print("\n--- Các ký tự (Bỏ qua space/tab) ---")

# Duyệt qua từng ký tự trong chuỗi đã nhập
for ch in s:
    # Phương thức .isspace() trả về True nếu ký tự là space, tab, newline, v.v.
    # Chúng ta sử dụng 'if not ch.isspace()' để chỉ in ra nếu nó KHÔNG phải là ký tự trắng.
    if not ch.isspace():
        print(ch)
