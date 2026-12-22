"""Lịch suất chiếu Galaxy Cinema: xếp theo giờ hoặc theo ghế trống, thêm suất, đặt vé."""
import re


def make_shows():
    """Có sẵn. Dữ liệu mẫu: list các suất [mã suất, tên phim, giờ HH:MM, số ghế trống]."""
    return [["S1", "Mắt Biếc 2", "19:30", 42], ["S2", "Lật Mặt 8", "09:15", 120], ["S3", "Mắt Biếc 2", "14:00", 5],
            ["S4", "Hoạt hình Tí Hon", "10:45", 0], ["S5", "Lật Mặt 8", "21:50", 42]]


def check_time(text):
    """Giờ dạng HH:MM từ 08:00 đến 23:59; trả chuỗi đã bỏ khoảng trắng."""
    value = str(text).strip()
    if not re.fullmatch(r"\d{2}:\d{2}", value):
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    hour, minute = map(int, value.split(":"))
    if hour < 8 or hour > 23 or minute < 0 or minute > 59:
        raise ValueError("Giờ chiếu phải có dạng HH:MM từ 08:00 đến 23:59")
    return value


def find_show(shows, code):
    """Suất có mã code (không phân biệt hoa thường); không có thì ValueError."""
    wanted = str(code).strip().casefold()
    for show in shows:
        if show[0].casefold() == wanted:
            return show
    raise ValueError(f"Không có suất {str(code).strip().upper()}")


def add_show(shows, code, film, time_text, seats_text):
    """Thêm suất; trả mã suất."""
    show_code = str(code).strip().upper()
    if not show_code or any(show[0].casefold() == show_code.casefold() for show in shows):
        raise ValueError(f"Mã suất trống hoặc đã có: {show_code}")

    film_name = str(film).strip()
    if not film_name:
        raise ValueError("Tên phim không được để trống")

    show_time = check_time(time_text)

    try:
        seats = int(str(seats_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")
    if str(seats).strip() != str(seats_text).strip() or not 0 <= seats <= 200:
        raise ValueError("Số ghế phải là số nguyên từ 0 đến 200")

    shows.append([show_code, film_name, show_time, seats])
    return show_code


def show_before(a, b, mode):
    """Trả True nếu suất a phải đứng trước suất b theo cách xếp đã chọn."""
    if mode == "gio":
        return (a[2], a[0].casefold()) < (b[2], b[0].casefold())
    if mode == "ghe":
        return (-a[3], a[0].casefold()) < (-b[3], b[0].casefold())
    raise ValueError("Cách xếp không hợp lệ")


def sort_shows(shows, mode):
    """(list MỚI đã xếp, số lượt) bằng Bubble sort có cờ; mode "gio": giờ tăng dần, "ghe": ghế trống giảm dần; cùng khóa theo mã."""
    result = [show[:] for show in shows]
    n = len(result)
    if n < 2:
        return result, 0

    passes = 0
    for end in range(n - 1, 0, -1):
        passes += 1
        swapped = False
        for index in range(end):
            if not show_before(result[index], result[index + 1], mode):
                result[index], result[index + 1] = result[index + 1], result[index]
                swapped = True
        if not swapped:
            break
    return result, passes


def book(shows, code, qty_text):
    """Đặt qty vé (1 đến 10) cho suất code; trả số ghế còn lại."""
    show = find_show(shows, code)
    try:
        quantity = int(str(qty_text).strip())
    except (TypeError, ValueError):
        raise ValueError("Số vé phải từ 1 đến 10")
    if str(quantity) != str(qty_text).strip() or not 1 <= quantity <= 10:
        raise ValueError("Số vé phải từ 1 đến 10")
    if quantity > show[3]:
        raise ValueError(f"Suất {show[0]} chỉ còn {show[3]} ghế")
    show[3] -= quantity
    return show[3]
