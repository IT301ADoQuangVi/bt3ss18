"""Chương trình menu dòng lệnh lịch suất chiếu Galaxy Cinema. Chạy: python main.py"""
from suat_chieu import make_shows, add_show, sort_shows, book


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    """Vòng lặp menu; chức năng 1 có menu phụ; lỗi in theo đúng mẫu đề bài."""
    shows = make_shows()

    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()

        if choice == "1":
            print("1. Theo giờ chiếu")
            print("2. Theo ghế trống")
            mode_choice = input("Xếp theo (1-2): ").strip()
            if mode_choice not in ("1", "2"):
                print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                continue

            mode = "gio" if mode_choice == "1" else "ghe"
            ordered, passes = sort_shows(shows, mode)
            for code, film, show_time, seats in ordered:
                seat_text = "Hết vé" if seats == 0 else f"{seats} ghế trống"
                print(f"{code} | {show_time} | {film} | {seat_text}")
            print(f"(xếp xong sau {passes} lượt)")

        elif choice == "2":
            try:
                code = input("Mã suất: ")
                film = input("Tên phim: ")
                show_time = input("Giờ chiếu (HH:MM): ")
                seats = input("Số ghế trống: ")
                added_code = add_show(shows, code, film, show_time, seats)
                print(f"Đã thêm suất {added_code}")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "3":
            try:
                code = input("Mã suất cần đặt: ")
                quantity = input("Số vé cần đặt: ")
                remaining = book(shows, code, quantity)
                print(f"Đặt vé thành công. Còn {remaining} ghế")
            except ValueError as error:
                print(f"Lỗi: {error}")

        elif choice == "4":
            print("Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 4.")


if __name__ == "__main__":
    main()
