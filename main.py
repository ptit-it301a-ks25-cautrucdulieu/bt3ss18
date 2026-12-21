from suat_chieu import make_shows, bubble_sort_shows, add_show, book_tickets


def show_menu():
    print("===== GALAXY CINEMA - LỊCH SUẤT CHIẾU =====")
    print("1. Xem suất chiếu")
    print("2. Thêm suất chiếu")
    print("3. Đặt vé")
    print("4. Thoát")


def main():
    shows = make_shows()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-4): ").strip()
        if choice == "1":
            print("1. Theo giờ chiếu")
            print("2. Theo ghế trống")
            sort_choice = input("Xếp theo (1-2): ").strip()
            if sort_choice not in ("1", "2"):
                print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 2.")
                continue
            ordered, passes = bubble_sort_shows(shows, int(sort_choice))
            for code, movie, show_time, seats in ordered:
                seat_text = "Hết vé" if seats == 0 else f"{seats} ghế trống"
                print(f"{code} | {show_time} | {movie} | {seat_text}")
            print(f"(xếp xong sau {passes} lượt)")
        elif choice == "2":
            code = input("Mã suất: ")
            movie = input("Tên phim: ")
            show_time = input("Giờ chiếu (HH:MM): ")
            seats_text = input("Số ghế trống: ").strip()
            try:
                seats = int(seats_text)
            except ValueError:
                seats = None
            ok, message = add_show(shows, code, movie, show_time, seats)
            print(message if ok else f"Lỗi: {message}")
        elif choice == "3":
            code = input("Mã suất: ")
            tickets_text = input("Số vé: ").strip()
            try:
                tickets = int(tickets_text)
            except ValueError:
                tickets = None
            ok, message = book_tickets(shows, code, tickets)
            print(message if ok else f"Lỗi: {message}")
        elif choice == "4":
            print("Đã thoát chương trình.")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập 1 hoặc 4.")
        print()


if __name__ == "__main__":
    main()
