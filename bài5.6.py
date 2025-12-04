from tkinter import *
from tkinter import messagebox

# 1. Định nghĩa các hàm cho Menu
def NewFile():
    print("New File!")
    # Bước 3: Hàm thực hiện chức năng New File (Hiện thông báo)
    messagebox.showinfo("New File", "Bạn đã chọn 'New'!")

def OpenFile():
    print("Open File!")
    # Bước 3: Hàm thực hiện chức năng Open File (Hiện thông báo)
    messagebox.showinfo("Open File", "Bạn đã chọn 'Open'!")

def Exit():
    print("Exit!")
    # Bước 3: Hàm thực hiện chức năng Exit
    if messagebox.askyesno("Thoát", "Bạn có muốn thoát chương trình?"):
        root.quit()

def InsText():
    print("Insert Text!")
    # Bước 3: Hàm thực hiện chức năng Insert Text (Hiện thông báo)
    messagebox.showinfo("Insert Text", "Bạn đã chọn 'Text'!")

def InsPic():
    print("Insert Picture!")
    # Bước 3: Hàm thực hiện chức năng Insert Picture (Hiện thông báo)
    messagebox.showinfo("Insert Picture", "Bạn đã chọn 'Picture'!")

def About():
    print("This is a simple example of a menu")
    messagebox.showinfo("Về chương trình", "Chương trình ví dụ Menu sử dụng Tkinter.")

# 2. Tạo cửa sổ chính (root)
root = Tk()
root.title("tk") # Đặt tiêu đề cho cửa sổ

# 3. Tạo thanh Menu
menu = Menu(root)
root.config(menu=menu) # Gán thanh menu vào cửa sổ

# 4. Tạo Menu "File"
filemenu = Menu(menu, tearoff=0)
menu.add_cascade(label="File", menu=filemenu)

# Thêm các mục con vào Menu "File" (Bước 2: Thay đổi cần thiết để được kết quả như hình)
filemenu.add_command(label="New", command=NewFile)
filemenu.add_command(label="Open", command=OpenFile) # Thêm mục "Open"
filemenu.add_separator()
filemenu.add_command(label="Exit", command=Exit) # Thay command từ root.quit thành Exit

# 5. Tạo Menu "Insert" (Bước 2: Thêm Menu "Insert")
insertmenu = Menu(menu, tearoff=0)
menu.add_cascade(label="Insert", menu=insertmenu)

# Thêm các mục con vào Menu "Insert"
insertmenu.add_command(label="Text", command=InsText)
insertmenu.add_command(label="Picture", command=InsPic)

# 6. Tạo Menu "Help"
helpmenu = Menu(menu, tearoff=0)
menu.add_cascade(label="Help", menu=helpmenu)

# Thêm các mục con vào Menu "Help"
helpmenu.add_command(label="About...", command=About)

# 7. Chạy vòng lặp chính của ứng dụng
mainloop()
