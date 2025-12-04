class Nguoi:
    """
    Lớp cơ sở (Base Class) đại diện cho Người.
    """
    # Phương thức getGender cơ sở, trả về giá trị mặc định
    def getGender(self):
        """
        Trả về giới tính mặc định.
        """
        return "Unknown"

class Nam(Nguoi):
    """
    Lớp con (Child Class) kế thừa từ Nguoi, đại diện cho giới tính Nam.
    """
    # Ghi đè (Override) phương thức getGender()
    def getGender(self):
        """
        Trả về giới tính là Nam.
        """
        return "Nam"

class Nu(Nguoi):
    """
    Lớp con (Child Class) kế thừa từ Nguoi, đại diện cho giới tính Nữ.
    """
    # Ghi đè (Override) phương thức getGender()
    def getGender(self):
        """
        Trả về giới tính là Nữ.
        """
        return "Nữ"

# --- PHẦN SỬ DỤNG VÀ KIỂM TRA ---

# Tạo đối tượng từ các lớp khác nhau
aNguoi = Nguoi()
aNam = Nam()
aNu = Nu()

print("--- KẾT QUẢ KIỂM TRA CLASS ---")
print(f"Giới tính của đối tượng Nguoi: {aNguoi.getGender()}")
print(f"Giới tính của đối tượng Nam: {aNam.getGender()}")
print(f"Giới tính của đối tượng Nu: {aNu.getGender()}")
