n = int(input("Enter a number--->"))

# Kiểm tra số chẵn hay lẻ bằng toán tử modulo (%)
if n % 2 == 0:
    # Nếu số dư khi chia cho 2 là 0, thì đó là số chẵn
    print("EVEN Number")
else:
    # Ngược lại, nếu số dư khác 0 (là 1), thì đó là số lẻ
    print("ODD Number")
