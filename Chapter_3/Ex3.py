# CHƯƠNG TRÌNH KIỂM TRA VÀ IN SỐ NGUYÊN TỐ

# 1. Định nghĩa hàm kiểm tra số nguyên tố
def is_prime(n):
    """
    Hàm kiểm tra một số nguyên n có phải là số nguyên tố hay không.
    Trả về True nếu là số nguyên tố, False nếu ngược lại.
    """
    # Số nhỏ hơn hoặc bằng 1 không phải là số nguyên tố
    if n <= 1:
        return False
        
    # Vòng lặp kiểm tra từ 2 đến n-1 theo gợi ý của đề bài
    for i in range(2, n):
        # Nếu n chia hết cho bất kỳ số i nào, thì n không phải số nguyên tố
        if n % i == 0:
            return False
            
    # Nếu đi hết vòng lặp mà không chia hết cho số nào, n là số nguyên tố
    return True


# 2. Đoạn code bên ngoài gọi hàm để in ra các số nguyên tố từ 1 đến 100
def main():
    print("--- CÁC SỐ NGUYÊN TỐ TỪ 1 ĐẾN 100 ---")
    
    dem_so_luong = 0  # Biến đếm bổ sung để thống kê cho đẹp mắt
    
    # Duyệt từ 1 đến 100 (range dừng ở 101 để lấy cả số 100)
    for i in range(1, 101):
        if is_prime(i):
            print(i, end=" ") # In các số trên cùng một hàng, cách nhau bởi dấu cách
            dem_so_luong += 1
            
    print("\n" + "-"*35)
    print(f"Tổng cộng có {dem_so_luong} số nguyên tố trong khoảng từ 1 đến 100.")

# Chạy chương trình
if __name__ == "__main__":
    main()