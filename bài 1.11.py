# 1. Khởi tạo danh sách thứ nhất
l = [1, 'python', 4, 7]

# 2. Khởi tạo danh sách thứ hai
k = ['cse', 2, 'guntur', 8]

# 3. Khởi tạo một danh sách rỗng để lưu trữ các danh sách khác
m = []

# 4. Thêm danh sách l vào danh sách m (lúc này m là list chứa list l)
m.append(l)

# 5. Thêm danh sách k vào danh sách m (lúc này m là list chứa list l và list k)
m.append(k)

# 6. In ra danh sách m (là một danh sách lồng nhau)
print(m)

# 7. Khởi tạo một dictionary d và gán các danh sách vào dưới dạng giá trị (value)
# {
#   1: [1, 'python', 4, 7],      (Khóa là 1, Giá trị là list l)
#   2: ['cse', 2, 'guntur', 8], (Khóa là 2, Giá trị là list k)
#   'combine_list': [[1, 'python', 4, 7], ['cse', 2, 'guntur', 8]] (Khóa là chuỗi, Giá trị là list m)
# }
d = {1: l, 2: k, 'combine_list': m}

# 8. In ra dictionary d đã tạo
print(d)
