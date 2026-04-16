# CHƯƠNG TRÌNH QUẢN LÝ DANH BẠ (CONTACT BOOK)

# 1. Hàm thêm liên hệ mới
def add_contact(danh_ba):
    ten = input("Nhập tên liên hệ: ").strip()
    sdt = input("Nhập số điện thoại: ").strip()
    
    # Định dạng chuỗi theo yêu cầu: "Tên - Số điện thoại"
    lien_he = f"{ten} - {sdt}"
    danh_ba.append(lien_he)
    print(f"✅ Đã thêm: {lien_he} thành công!")

# 2. Hàm hiển thị tất cả danh bạ
def show_contacts(danh_ba):
    print("\n--- DANH SÁCH LIÊN HỆ ---")
    if not danh_ba:
        print("Chưa có liên hệ nào.")
    else:
        # Sử dụng enumerate để lấy số thứ tự bắt đầu từ 1
        for i, lien_he in enumerate(danh_ba, start=1):
            print(f"{i}. {lien_he}")
    print("-------------------------")

# 3. Hàm tìm kiếm liên hệ
def search_contacts(danh_ba):
    ten_tim_kiem = input("Nhập tên cần tìm: ").strip().lower()
    tim_thay = False
    
    print(f"\nKết quả tìm kiếm cho '{ten_tim_kiem}':")
    for lien_he in danh_ba:
        # Kiểm tra nếu tên (không phân biệt hoa thường) tồn tại trong chuỗi liên hệ
        if ten_tim_kiem in lien_he.lower():
            print(f"🔍 {lien_he}")
            tim_thay = True
            
    if not tim_thay:
        print("❌ Không tìm thấy liên hệ nào khớp với tên vừa nhập.")

# 4. Hàm main điều phối tổng thể
def main():
    # Khởi tạo danh sách danh bạ rỗng
    my_contacts = []
    
    while True:
        # Hiển thị Menu giao diện
        print("\n=== HỆ THỐNG QUẢN LÝ DANH BẠ ===")
        print("1. Thêm liên hệ mới")
        print("2. Hiển thị tất cả danh bạ")
        print("3. Tìm kiếm liên hệ")
        print("4. Thoát chương trình")
        print("================================")
        
        luachon = input("Nhập lựa chọn của bạn (1-4): ")
        
        if luachon == '1':
            add_contact(my_contacts)
        elif luachon == '2':
            show_contacts(my_contacts)
        elif luachon == '3':
            search_contacts(my_contacts)
        elif luachon == '4':
            print("👋 Đang thoát hệ thống... Tạm biệt!")
            break
        else:
            print("⚠️ Lựa chọn không hợp lệ, vui lòng thử lại.")

# Kích hoạt chương trình
if __name__ == "__main__":
    main()