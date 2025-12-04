def get_sum(*num):
    # Khởi tạo biến tạm để lưu tổng
    tmp = 0
    
    # *num nhận tất cả các tham số được truyền vào (1, 2, 3, 4, 5) 
    # và đóng gói chúng lại thành một Tuple (num là (1, 2, 3, 4, 5))
    
    # Duyệt qua từng phần tử (tham số) trong Tuple 'num'
    for i in num:
        # Cộng giá trị của từng phần tử vào biến tmp
        tmp += i
        
    # Trả về tổng cuối cùng
    return tmp

# Gọi hàm với một số lượng tham số tùy ý (ở đây là 5 tham số)
result = get_sum(1, 2, 3, 4, 5)

# In ra kết quả
print(result)
