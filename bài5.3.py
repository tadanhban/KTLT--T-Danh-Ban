import turtle

# Thiết lập màn hình
screen = turtle.Screen()
screen.setup(width=600, height=600)
screen.bgcolor("white") # Có thể đặt màu nền trắng cho dễ nhìn

# Thiết lập con rùa
painter = turtle.Turtle()
painter.speed(0) # Tốc độ vẽ nhanh nhất
painter.pensize(2)

# Danh sách màu cho hình vẽ (4 màu lặp lại)
colors_pattern = ["red", "green", "blue", "orange"] 

num_circles = 12 # Số lượng hình tròn để tạo hoa văn đối xứng

# Bắt đầu vẽ
for i in range(num_circles):
    # Chọn màu theo chu kỳ
    color_index = i % len(colors_pattern)
    painter.pencolor(colors_pattern[color_index])

    # Vẽ hình tròn
    painter.circle(100)
    
    # Quan trọng: Quay một góc cố định để định vị hình tròn tiếp theo
    # 360 độ / 12 hình tròn = 30 độ
    painter.right(30) 

# Ẩn con rùa sau khi vẽ xong
painter.hideturtle()

# Giữ màn hình mở cho đến khi người dùng đóng
turtle.done()
