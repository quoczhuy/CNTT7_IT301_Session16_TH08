"""Chương trình menu dòng lệnh tìm tài xế gần nhất Ahamove. Chạy: python main.py"""
from tai_xe_gan import make_drivers, add_driver, nearest_v1, nearest_v2, benchmark


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== AHAMOVE - TÀI XẾ GẦN NHẤT =====")
    print("1. Tìm k tài xế gần nhất")
    print("2. Thêm tài xế đang rảnh")
    print("3. Chọn giải pháp")
    print("4. Đo so sánh hai giải pháp")
    print("5. Thoát")


def main():
    """Vòng lặp menu; bắt đầu với giải pháp 2; lỗi dữ liệu in "Lỗi: <thông báo>"."""
    drivers = make_drivers()
    solution = "2"

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            k_text = input("Số tài xế cần tìm: ")
            try:
                res = nearest_v1(drivers, k_text) if solution == "1" else nearest_v2(drivers, k_text)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                details = ", ".join(f"{code} ({dist} m)" for code, dist in res)
                print(f"Giải pháp {solution}: {details}")
        elif choice == "2":
            code = input("Mã tài xế: ")
            dist = input("Khoảng cách (m): ")
            try:
                added = add_driver(drivers, code, dist)
            except ValueError as error:
                print(f"Lỗi: {error}")
            else:
                print(f"Đã thêm {added}")
        elif choice == "3":
            print("1. Giải pháp 1  2. Giải pháp 2")
            sub = input("Chọn giải pháp: ").strip()
            if sub in ("1", "2"):
                solution = sub
                print(f"Đang dùng giải pháp {solution}")
            else:
                print("Lỗi: Giải pháp phải là 1 hoặc 2")
        elif choice == "4":
            print("n | giải pháp 1 (ms) | giải pháp 2 (ms)")
            for size, ms_v1, ms_v2 in benchmark():
                print(f"{size} | {ms_v1:.1f} | {ms_v2:.1f}")
        elif choice == "5":
            print("Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
