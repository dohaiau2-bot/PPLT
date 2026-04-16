# CHƯƠNG TRÌNH TÍNH CƯỚC TAXI
# Đơn vị: VNĐ

def tinh_cuoc_taxi():
    try:
        # Nhập số km từ bàn phím, chuyển sang kiểu số thực (float) để tính toán chính xác
        so_km = float(input("Nhập số km đã di chuyển (k): "))

        # Kiểm tra nếu người dùng nhập số âm
        if so_km < 0:
            print("Số km không thể là số âm. Vui lòng nhập lại!")
            return

        # Khởi tạo biến lưu tổng tiền
        tong_tien = 0

        # Cấu trúc rẽ nhánh tính tiền theo lũy tiến (tiered pricing)
        if so_km <= 1:
            # Trường hợp 1: Đi không quá 1km
            tong_tien = so_km * 15000
        elif so_km <= 20:
            # Trường hợp 2: Từ km thứ 2 đến km thứ 20
            # 1km đầu tính giá 15.000, các km còn lại tính giá 12.000
            tong_tien = (1 * 15000) + (so_km - 1) * 12000
        else:
            # Trường hợp 3: Từ km thứ 21 trở đi
            # 1km đầu giá 15.000, 19km tiếp theo giá 12.000, còn lại giá 10.000
            tong_tien = (1 * 15000) + (19 * 12000) + (so_km - 20) * 10000

        # In kết quả ra màn hình, định dạng số tiền cho dễ nhìn
        print(f"--- KẾT QUẢ ---")
        print(f"Quãng đường: {so_km} km")
        print(f"Số tiền khách phải trả: {tong_tien:,.0f} VNĐ")

    except ValueError:
        print("Lỗi: Vui lòng nhập một số hợp lệ!")

# Chạy chương trình
if __name__ == "__main__":
    tinh_cuoc_taxi()