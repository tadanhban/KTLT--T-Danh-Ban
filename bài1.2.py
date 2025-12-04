import math
# Nhập tọa độ điểm thứ nhất (x1, y1)
x1 = int(input("Enter x1--->"))
y1 = int(input("Enter y1--->"))

# Nhập tọa độ điểm thứ hai (x2, y2)
x2 = int(input("Enter x2--->"))
y2 = int(input("Enter y2--->"))

# Tính bình phương hiệu tọa độ x: (x2 - x1)^2
d1 = (x2 - x1) * (x2 - x1)

# Tính bình phương hiệu tọa độ y: (y2 - y1)^2
d2 = (y2 - y1) * (y2 - y1)

# Tính khoảng cách: căn bậc hai của (d1 + d2)
# Công thức khoảng cách: d = sqrt((x2 - x1)^2 + (y2 - y1)^2)
res = math.sqrt(d1 + d2)

# In ra kết quả
print("Distance between two points:", res)
