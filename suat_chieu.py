import re


def make_shows():
    # [Mã suất, tên phim, giờ chiếu, số ghế trống]
    return [
        ["S1", "Mắt Biếc 2", "19:30", 42],
        ["S2", "Lật Mặt 8", "09:15", 120],
        ["S3", "Mắt Biếc 2", "14:00", 5],
        ["S4", "Hoạt hình Tí Hon", "10:45", 0],
        ["S5", "Lật Mặt 8", "21:50", 42],
    ]


def valid_time(show_time):
    if not isinstance(show_time, str) or not re.fullmatch(r"\d{2}:\d{2}", show_time):
        return False
    hour, minute = map(int, show_time.split(":"))
    return 8 <= hour <= 23 and 0 <= minute <= 59


def is_before_by_time(show_a, show_b):
    # Giờ tăng dần, cùng giờ thì mã tăng dần.
    return (show_a[2], show_a[0].casefold()) < (show_b[2], show_b[0].casefold())


def is_before_by_seats(show_a, show_b):
    # Ghế trống giảm dần, cùng số ghế thì mã tăng dần.
    if show_a[3] != show_b[3]:
        return show_a[3] > show_b[3]
    return show_a[0].casefold() < show_b[0].casefold()


def bubble_sort_shows(shows, sort_type):
    # Sắp xếp bản sao bằng Bubble sort có cờ dừng sớm.
    result = [show.copy() for show in shows]
    before = is_before_by_time if sort_type == 1 else is_before_by_seats
    passes = 0
    for end in range(len(result) - 1, 0, -1):
        swapped = False
        for index in range(end):
            if not before(result[index], result[index + 1]):
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        passes += 1
        if not swapped:
            break
    if len(result) <= 1:
        passes = 1 if result else 0
    return result, passes


def add_show(shows, code, movie, show_time, seats):
    code = code.strip().upper() if isinstance(code, str) else ""
    movie = movie.strip() if isinstance(movie, str) else ""
    if not code:
        return False, "Mã suất trống hoặc đã có: "
    if any(show[0].casefold() == code.casefold() for show in shows):
        return False, f"Mã suất trống hoặc đã có: {code}"
    if not movie:
        return False, "Tên phim không được để trống"
    if not valid_time(show_time):
        return False, "Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59"
    if not isinstance(seats, int) or isinstance(seats, bool) or not 0 <= seats <= 200:
        return False, "Số ghế phải là số nguyên từ 0 đến 200"
    shows.append([code, movie, show_time, seats])
    return True, f"Đã thêm suất {code}"


def book_tickets(shows, code, tickets):
    code = code.strip() if isinstance(code, str) else ""
    if not isinstance(tickets, int) or isinstance(tickets, bool) or not 1 <= tickets <= 10:
        return False, "Số vé phải từ 1 đến 10"
    for show in shows:
        if show[0].casefold() == code.casefold():
            if show[3] < tickets:
                return False, f"Suất {show[0]} chỉ còn {show[3]} ghế"
            show[3] -= tickets
            return True, f"Đã đặt {tickets} vé suất {show[0]}"
    return False, f"Không có suất {code.upper()}"
