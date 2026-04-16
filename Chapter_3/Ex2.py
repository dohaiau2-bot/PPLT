# CHƯƠNG TRÌNH TÍNH TỔNG CHẴN LẺ TỪ 1 ĐẾN N

def tinh_tong_chan_le():
    try:
        # Nhập số nguyên dương n từ bàn phím
        n = int(input("Nhập vào một số nguyên dương n: "))

        # Kiểm tra điều kiện số nguyên dương
        if n <= 0:
            print("Vui lòng nhập một số lớn hơn 0!")
            return

        # Khởi tạo các biến tích lũy (biến trạng thái)
        tong_chan = 0
        tong_le = 0

        # Duyệt vòng lặp từ 1 đến n (range dừng ở n+1 để lấy cả giá trị n)
        for i in range(1, n + 1):
            # Kiểm tra tính chẵn lẻ bằng toán tử chia lấy dư cho 2
            if i % 2 == 0:
                # Nếu chia hết cho 2 thì là số chẵn
                tong_chan += i  # Tương đương: tong_chan = tong_chan + i
            else:
                # Ngược lại là số lẻ
                tong_le += i    # Tương đương: tong_le = tong_le + i

        # In kết quả ra màn hình
        print(f"--- Kết quả cho n = {n} ---")
        print(f"1. Tổng các số lẻ từ 1 đến {n} là: {tong_le}")
        print(f"2. Tổng các số chẵn từ 1 đến {n} là: {tong_chan}")

    except ValueError:
        print("Lỗi: Bạn phải nhập vào một số nguyên!")

# Chạy hàm chính
if __name__ == "__main__":
    tinh_tong_chan_le()