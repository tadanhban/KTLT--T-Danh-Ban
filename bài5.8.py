import tkinter as tk
from tkinter import messagebox
from tkinter import ttk

def create_radio_button_form():
    # Hàm xử lý sự kiện khi nút "Click Me" được nhấn
    def on_click_me():
        # Lấy giá trị của biến điều khiển (var_choice), nó sẽ là 1, 2, hoặc 3
        choice_value = var_choice.get()
        
        # Tạo thông điệp hiển thị
        message = f"Thông tin bạn đã chọn là: {choice_value}"
        
        # Hiển thị thông báo (thay vì in ra console)
        messagebox.showinfo("Kết Quả Lựa Chọn", message)
        
        # Nếu muốn in ra console thay vì messagebox, sử dụng:
        # print(f"Giá trị lựa chọn: {choice_value}")

    # Khởi tạo cửa sổ chính
    root = tk.Tk()
    root.title("Welcome")
    
    # ⚠️ Lưu ý: Biến var_choice phải là một biến điều khiển của Tkinter (IntVar)
    # được khai báo ngoài hàm on_click_me() để cả hai có thể truy cập
    var_choice = tk.IntVar()
    # Gán giá trị mặc định cho Radio Button (ví dụ: chọn First=1 mặc định)
    var_choice.set(1) 

    # Sử dụng ttk.Frame để chứa các widget
    main_frame = ttk.Frame(root, padding="10 10 10 10")
    main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))

    # --- Tạo các Radio Button ---
    # Radio Button 1: Tương ứng với giá trị 1
    radio_first = ttk.Radiobutton(main_frame, text="First", variable=var_choice, value=1)
    radio_first.grid(row=0, column=0, sticky=tk.W, padx=5)

    # Radio Button 2: Tương ứng với giá trị 2
    radio_second = ttk.Radiobutton(main_frame, text="Second", variable=var_choice, value=2)
    radio_second.grid(row=0, column=1, sticky=tk.W, padx=5)

    # Radio Button 3: Tương ứng với giá trị 3
    radio_third = ttk.Radiobutton(main_frame, text="Third", variable=var_choice, value=3)
    radio_third.grid(row=0, column=2, sticky=tk.W, padx=5)

    # --- Tạo Button "Click Me" ---
    # Gán hàm on_click_me làm lệnh (command) khi nút được nhấn
    click_me_button = ttk.Button(main_frame, text="Click Me", command=on_click_me)
    click_me_button.grid(row=0, column=3, sticky=tk.E, padx=10)
    
    # Chạy vòng lặp sự kiện chính
    root.mainloop()

# Bỏ comment dòng dưới để chạy phần b
create_radio_button_form()
