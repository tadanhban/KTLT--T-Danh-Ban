import tkinter
import random

# Danh sách màu có thể có.
colours = ['Red', 'Blue', 'Green', 'Pink', 'Black',
           'Yellow', 'Orange', 'White', 'Purple', 'Brown']
score = 0
# Bước 2: Thay đổi thời gian chơi từ 30s thành 120s.
timeleft = 120

# Hàm sẽ bắt đầu trò chơi.
def startGame(event):
    if timeleft == 120:  # Kiểm tra thời gian chơi ban đầu đã thay đổi chưa
        # Bắt đầu bộ đếm ngược.
        countdown()

    # Chạy hàm để chọn màu tiếp theo.
    nextColour()

# Hàm để chọn và hiển thị màu.
def nextColour():
    # Sử dụng các biến toàn cục 'score' và 'timeleft' đã khai báo ở trên.
    global score
    global timeleft

    # Kiểm tra xem trò chơi có đang diễn ra hay không
    if timeleft > 0:
        # Làm cho hộp nhập văn bản (text entry box) hoạt động.
        e.focus_set()

        # Kiểm tra nếu màu được gõ trùng với màu của văn bản
        # LƯU Ý: Điều này chỉ xảy ra khi người chơi nhấn Enter sau khi trò chơi đã bắt đầu.
        if e.get().lower() == colours[1].lower():
            # Bước 3: Thay đổi điểm cộng cho mỗi lần đoán đúng là 2, mỗi lần đoán sai là -1.
            score += 2 # Cộng 2 điểm cho lần đoán đúng
        elif e.get() != "":
             score -= 1 # Trừ 1 điểm cho lần đoán sai (nếu đã gõ gì đó và nó không đúng)

        # Xóa hộp nhập văn bản.
        e.delete(0, tkinter.END)

        # Trộn danh sách màu.
        random.shuffle(colours)

        # Thay đổi màu để gõ, bằng cách thay đổi
        # văn bản và màu thành giá trị màu ngẫu nhiên.
        label.config(fg = str(colours[1]), text = str(colours[0]))

        # Cập nhật điểm số.
        scoreLabel.config(text = "Score: " + str(score))

# Hàm đếm ngược thời gian.
def countdown():
    global timeleft

    # Nếu trò chơi đang diễn ra, tức là còn thời gian
    if timeleft > 0:
        # Giảm bộ đếm thời gian.
        timeleft -= 1

        # Cập nhật nhãn thời gian còn lại.
        timeLeftLabel.config(text = "Time left: " + str(timeleft))

        # Chạy lại hàm sau 1 giây.
        timeLeftLabel.after(1000, countdown)

# Code Driver
# Tạo cửa sổ GUI.
root = tkinter.Tk()

# Đặt tiêu đề.
root.title("COLORGAME")

# Đặt kích thước.
root.geometry("375x200")

# Thêm nhãn hướng dẫn
instructions = tkinter.Label(root, text = "Type in the colour"
                        " of the words, and not"
                        " the word text!",
                        font = ('Helvetica', 12))
instructions.pack()

# Thêm nhãn điểm số
scoreLabel = tkinter.Label(root, text = "Press enter to start",
                        font = ('Helvetica', 12))
scoreLabel.pack()

# Thêm nhãn thời gian còn lại
timeLeftLabel = tkinter.Label(root, text = "Time left: " + str(timeleft),
                        font = ('Helvetica', 12))
timeLeftLabel.pack()

# Thêm nhãn để hiển thị màu
label = tkinter.Label(root, font = ('Helvetica', 60))
label.pack()

# Thêm hộp nhập văn bản để gõ màu
e = tkinter.Entry(root)

# Chạy hàm 'startGame' khi phím enter được nhấn
root.bind('<Return>', startGame)
e.pack()

# Đặt tiêu điểm vào hộp nhập.
e.focus_set()

# Bắt đầu GUI
root.mainloop()
