i = 1 # i được gán cố định là 1 (tử số của số nghịch đảo)

# Vòng lặp for cho j chạy từ 2 (bao gồm) đến 10 (không bao gồm)
for j in range(2, 10):
    # In ra giá trị của i và j
    print("i:", i, "j:", j)
    
    # In ra phân số nghịch đảo dưới dạng chuỗi (ví dụ: 1/2)
    print(i, "/", j)
    
    # In ra kết quả thập phân của số nghịch đảo (i/j)
    # Lưu ý: Trong Python 3, phép chia '/' luôn trả về số thực (float)
    print(i / j)
    
    # Thêm dòng phân cách để dễ đọc
    print("-" * 20)
