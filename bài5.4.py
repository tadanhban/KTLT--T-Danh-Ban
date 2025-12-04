# 1. Nhập thư viện tkinter
from tkinter import *

# =================================================================
# a) Xây dựng cửa sổ đồ họa (window form)
# =================================================================

# Khởi tạo đối tượng cửa sổ chính (window form)
window = Tk() 

# Đặt tiêu đề cho cửa sổ
window.title("Welcome to LikeGeeks app")

# Đặt kích thước mặc định cho cửa sổ: 350 pixels (ngang) x 200 pixels (dọc)
window.geometry('350x200')

# Tạo một Label (Nhãn) để hiển thị thông báo
lbl = Label(window, text="Hello")

# Sử dụng layout grid: đặt Label vào cột 0, hàng 0
lbl.grid(column=0, row=0)

# =================================================================
# c) Xây dựng phương thức xử lý sự kiện phím bấm
# =================================================================

# Định nghĩa hàm (phương thức) sẽ được gọi khi nút bấm (Button) được click
def clicked():
    # Cập nhật thuộc tính 'text' của Label (lbl)
    lbl.configure(text="Button was clicked !!")
    
# =================================================================
# b) Thêm một widget (button) vào window form
# d) Thay đổi màu nền (bg) và màu chữ (fg) của button
# =================================================================

# Tạo một Button (Nút bấm)
btn = Button(
    window,                     # Đặt Button vào cửa sổ 'window'
    text="Click Me",            # Văn bản hiển thị trên nút
    command=clicked,            # Gán hàm 'clicked' để xử lý sự kiện khi nút được bấm (c)
    bg="green",                 # Đặt màu nền (bg - background) là xanh lá cây (d)
    fg="white"                  # Đặt màu chữ (fg - foreground) là trắng (d)
)

# Sử dụng layout grid: đặt Button vào cột 1, hàng 0
btn.grid(column=1, row=0)

# Bắt đầu vòng lặp chính của ứng dụng. Lệnh này giữ cho cửa sổ hiển thị
# và lắng nghe các sự kiện (như click chuột) từ người dùng.
window.mainloop()
