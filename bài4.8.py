# Bài tập 1: Viết hàm sum() tính tổng hai số và in ra
# Code này tuân theo logic trong hình ảnh mẫu (image_b4e016.png)
def sum(a, b):
    """
    Hàm tính tổng hai số a và b, sau đó in ra kết quả.
    """
    # Tính tổng (a + b) và chuyển kết quả sang chuỗi để nối
    print("sum = " + str(a + b))

print("--- THỰC THI HÀM SUM ---")

# Tính tổng 2 số 4, 5
print("Tính tổng 4 và 5:")
sum(4, 5)

# Tính tổng 2 số 3, 7
print("\nTính tổng 3 và 7:")
sum(3, 7)
