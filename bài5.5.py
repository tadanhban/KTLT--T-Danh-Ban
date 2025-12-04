import tkinter as tk

# Khởi tạo cửa sổ chính
root = tk.Tk()
root.title("tk")

# Khởi tạo biến điều khiển (variable) để lưu trữ lựa chọn
v = tk.IntVar()
# Thiết lập giá trị mặc định là 1 (tương ứng với Python 1)
v.set(1)

# Danh sách các ngôn ngữ lập trình với (Tên, Giá trị)
# Giá trị ở đây là số nguyên, tương ứng với val trong enumerate
languages = [
    ("Python 1", 1),
    ("Perl 2", 2),
    ("Java 3", 3),
    ("C++ 4", 4),
    ("C 5", 5)
]

# Hàm xử lý khi một lựa chọn được chọn
def ShowChoice():
    # In ra giá trị của lựa chọn hiện tại (ví dụ: 1, 2, 3, 4, hoặc 5)
    print(v.get())
    
    # Có thể thêm logic để hiển thị tên ngôn ngữ đã chọn
    # current_val = v.get()
    # current_language = next((lang[0] for lang in languages if lang[1] == current_val), "Không rõ")
    # print(f"Bạn đã chọn: {current_language}")


# Tạo Label
tk.Label(
    root,
    text="""Choose your favourite
programming language:""",
    justify=tk.LEFT,
    padx=20
).pack(anchor=tk.W)

# Tạo Frame để chứa các Radiobutton (cho bố cục giống hình ảnh)
radio_frame = tk.Frame(root, borderwidth=1, relief="solid")
radio_frame.pack(padx=5, pady=5)

# Tạo các Radiobutton
# Sử dụng indicatoron=0 để biến Radiobutton thành nút bấm
for text, val in languages:
    tk.Radiobutton(
        radio_frame,
        text=text,
        indicatoron=0,  # Tắt indicator (vòng tròn/ô vuông)
        width=20,       # Đặt chiều rộng cho nút
        padx=20,        # Padding bên trong nút
        variable=v,     # Biến điều khiển
        command=ShowChoice,
        value=val,
        # relief="flat", # Có thể thử các kiểu relief khác nhau
        # bd=1,
        anchor=tk.W     # Căn lề text bên trong nút về phía Tây (Left)
    ).pack(fill=tk.X) # Dùng fill=tk.X để nút lấp đầy chiều rộng của Frame

# Bắt đầu vòng lặp sự kiện chính
root.mainloop()
