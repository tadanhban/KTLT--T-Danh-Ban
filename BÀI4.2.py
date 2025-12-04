class Hinhchunhat:
    """
    Định nghĩa một lớp (class) Hinhchunhat (Rectangle)
    được xây dựng từ chiều dài (dai) và chiều rộng (rong).
    """

    # Phương thức khởi tạo (Constructor)
    def __init__(self, dai, rong):
        """
        Khởi tạo đối tượng Hinhchunhat với hai thuộc tính:
        :param dai: Chiều dài của hình chữ nhật
        :param rong: Chiều rộng của hình chữ nhật
        """
        self.chieu_dai = dai
        self.chieu_rong = rong

    # Phương thức tính diện tích (Method)
    def tinh_dien_tich(self):
        """
        Tính và trả về diện tích của hình chữ nhật.
        Diện tích = Chiều dài * Chiều rộng
        """
        return self.chieu_dai * self.chieu_rong

# --- PHẦN SỬ DỤNG LỚP ---

# 1. Tạo một đối tượng Hinhchunhat mới (ví dụ: chiều dài 10, chiều rộng 5)
hcn1 = Hinhchunhat(10, 5)

# 2. Truy cập và in ra các thuộc tính
print("--- THÔNG TIN HÌNH CHỮ NHẬT ---")
print(f"Chiều dài: {hcn1.chieu_dai}")
print(f"Chiều rộng: {hcn1.chieu_rong}")

# 3. Gọi method tinh_dien_tich() để tính diện tích
dien_tich = hcn1.tinh_dien_tich()

# 4. In ra kết quả
print(f"Diện tích của hình chữ nhật là: {dien_tich}") 

# Ví dụ thêm: Tạo một đối tượng khác
hcn2 = Hinhchunhat(8, 4)
print(f"\nDiện tích hình chữ nhật thứ hai (dài 8, rộng 4) là: {hcn2.tinh_dien_tich()}")
