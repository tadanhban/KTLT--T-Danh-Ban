import math

class Circle:
    """
    Định nghĩa một lớp (class) Circle (Hình tròn)
    được xây dựng từ bán kính (radius).
    """

    # Hằng số Pi cho tính toán chính xác
    PI = math.pi 

    # Phương thức khởi tạo (Constructor)
    def __init__(self, r):
        """
        Khởi tạo đối tượng Circle với thuộc tính:
        :param r: Bán kính của hình tròn
        """
        self.radius = r

    # Phương thức tính diện tích
    def area(self):
        """
        Tính và trả về diện tích của hình tròn.
        Công thức: Diện tích = PI * r^2
        """
        # self.radius ** 2 là r^2
        return self.PI * (self.radius ** 2)

    # Phương thức tính chu vi
    def perimeter(self):
        """
        Tính và trả về chu vi (chu vi) của hình tròn.
        Công thức: Chu vi = 2 * PI * r
        """
        return 2 * self.PI * self.radius

# --- PHẦN SỬ DỤNG LỚP ---

# 1. Tạo một đối tượng Circle mới (ví dụ: bán kính 7)
r = 7
aCircle = Circle(r)

# 2. Gọi các method để tính toán
dien_tich = aCircle.area()
chu_vi = aCircle.perimeter()

# 3. In ra kết quả
print(f"--- THÔNG TIN HÌNH TRÒN (Bán kính r = {r}) ---")
print(f"Diện tích hình tròn là: {dien_tich:.2f}") # Làm tròn 2 chữ số thập phân
print(f"Chu vi hình tròn là: {chu_vi:.2f}")

# Ví dụ thêm: Bán kính 10
aCircle2 = Circle(10)
print(f"\nDiện tích hình tròn (r=10) là: {aCircle2.area():.2f}")
