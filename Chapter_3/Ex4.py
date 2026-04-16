# CHƯƠNG TRÌNH XỬ LÝ DANH SÁCH (MẢNG)
# Yêu cầu: Không sử dụng max(), min() có sẵn

# 1. Hàm tìm số lớn nhất
def find_max(lst):
    # Giả định phần tử đầu tiên là số lớn nhất
    max_val = lst[0]
    # Duyệt qua các phần tử còn lại trong danh sách
    for x in lst:
        if x > max_val:
            # Nếu tìm thấy số lớn hơn, cập nhật max_val
            max_val = x
    return max_val

# 2. Hàm tìm số nhỏ nhất
def find_min(lst):
    # Giả định phần tử đầu tiên là số nhỏ nhất
    min_val = lst[0]
    # Duyệt qua từng phần tử
    for x in lst:
        if x < min_val:
            # Nếu tìm thấy số nhỏ hơn, cập nhật min_val
            min_val = x
    return min_val

# 3. Chạy thử nghiệm
def main():
    # Khởi tạo mảng điểm số theo đề bài
    diem_so = [6.5, 8.0, 4.5, 9.5, 7.0]
    
    # Gọi hàm và lưu kết quả
    max_score = find_max(diem_so)
    min_score = find_min(diem_so)
    
    # In kết quả ra màn hình
    print(f"Danh sách điểm số: {diem_so}")
    print(f"--- Kết quả ---")
    print(f"Điểm cao nhất: {max_score}")
    print(f"Điểm thấp nhất: {min_score}")

# Chạy chương trình
if __name__ == "__main__":
    main()