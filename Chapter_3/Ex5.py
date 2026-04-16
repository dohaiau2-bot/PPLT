# CHƯƠNG TRÌNH MÁY TÍNH ĐIỆN TỬ (CALCULATOR BOT)

# 1. Các hàm tính toán cơ bản
def cong(a, b):
    return a + b

def tru(a, b):
    return a - b

def nhan(a, b):
    return a * b

def chia(a, b):
    if b == 0:
        return "Lỗi chia cho 0"
    return a / b

# 2. Hàm hiển thị Menu
def hien_thi_menu():
    print("\n--- MÁY TÍNH BỎ TÚI ---")
    print("1. Cộng (+)")
    print("2. Trừ (-)")
    print("3. Nhân (*)")
    print("4. Chia (/)")
    print("5. Thoát")
    print("-----------------------")

# 3. Luồng thực thi chính
def main():
    while True:
        hien_thi_menu()
        luachon = input("Nhập lựa chọn của bạn (1-5): ")

        # Nếu chọn 5 thì kết thúc vòng lặp
        if luachon == '5':
            print("Cảm ơn bạn đã sử dụng máy tính. Tạm biệt!")
            break

        # Kiểm tra lựa chọn hợp lệ từ 1 đến 4
        if luachon in ['1', '2', '3', '4']:
            try:
                # Yêu cầu nhập số a và b
                a = float(input("Nhập số thứ nhất (a): "))
                b = float(input("Nhập số thứ hai (b): "))

                if luachon == '1':
                    print(f"Kết quả: {a} + {b} = {cong(a, b)}")
                elif luachon == '2':
                    print(f"Kết quả: {a} - {b} = {tru(a, b)}")
                elif luachon == '3':
                    print(f"Kết quả: {a} * {b} = {nhan(a, b)}")
                elif luachon == '4':
                    ket_qua = chia(a, b)
                    if ket_qua == "Lỗi chia cho 0":
                        print(ket_qua)
                    else:
                        print(f"Kết quả: {a} / {b} = {ket_qua}")
            except ValueError:
                print("Lỗi: Vui lòng nhập số thực hợp lệ!")
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1 đến 5.")

# Chạy chương trình
if __name__ == "__main__":
    main()