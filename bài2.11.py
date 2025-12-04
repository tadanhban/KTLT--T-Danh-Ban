import math

def benefit(t, n, k):
    """
    Tính tổng số tiền nhận được sau k tháng gửi tiết kiệm (lãi kép).

    Args:
        t (float): Lãi suất theo tháng (t%)
        n (float): Số vốn ban đầu
        k (int): Số tháng gửi

    Returns:
        float: Tổng số tiền nhận được sau k tháng
    """
    # 1. Chuyển lãi suất t% thành lãi suất thập phân r
    r = t / 100.0
    
    # 2. Tính tổng số tiền A = n * (1 + r)^k
    # math.pow(base, exp) tính lũy thừa base^exp
    total_amount = n * math.pow(1 + r, k)
    
    return total_amount

# --- Phần Nhập liệu và Kiểm tra ---

print("--- CHƯƠNG TRÌNH TÍNH LÃI TIẾT KIỆM (LÃI KÉP) ---")

try:
    # Nhập lãi suất t (dạng %)
    t_input = float(input("Nhập lãi suất t% (ví dụ: 0.5 cho 0.5%): "))
    if t_input < 0:
        raise ValueError("Lãi suất không được là số âm.")

    # Nhập số vốn ban đầu n
    n_input = float(input("Nhập số vốn ban đầu n: "))
    if n_input <= 0:
        raise ValueError("Số vốn ban đầu phải là số dương.")

    # Nhập số tháng gửi k
    k_input = int(input("Nhập số tháng gửi k: "))
    if k_input < 0:
        raise ValueError("Số tháng gửi không được là số âm.")
        
    # Gọi hàm để tính số tiền
    so_tien_nhan_duoc = benefit(t_input, n_input, k_input)
    
    # In ra kết quả, làm tròn đến 2 chữ số thập phân (thường dùng cho tiền tệ)
    print("\n--- KẾT QUẢ ---")
    print(f"Lãi suất hàng tháng: {t_input}%")
    print(f"Số tháng gửi: {k_input} tháng")
    print(f"Số vốn ban đầu: {n_input:,.0f} VNĐ")
    print(f"Tổng số tiền nhận được sau {k_input} tháng là: {so_tien_nhan_duoc:,.2f} VNĐ")
    
except ValueError as e:
    print(f"\nLỗi đầu vào: {e}. Vui lòng nhập lại với giá trị hợp lệ.")
