
"""Nghiệp vụ nhật ký quẹt thẻ ra vào tòa nhà văn phòng Viettel Tower.

Mỗi lượt quẹt là một list: [mã thẻ, giờ quẹt tính bằng phút từ 00:00].
Nhật ký xếp theo thời gian, cũ trước mới sau.
"""
import timeit
import re

SAMPLE_LOGS = [
    ["VT1024", 470], ["VT2048", 475], ["VT1024", 485], ["VT3001", 490],
    ["VT2048", 520], ["VT1024", 720], ["VT3001", 725], ["VT4096", 810],
]


def make_logs():
    """Có sẵn. Trả về bản sao nhật ký mẫu."""
    return [log[:] for log in SAMPLE_LOGS]


def make_big_logs(n):
    """Có sẵn. Nhật ký giả lập n lượt (xếp theo thời gian) dùng để đo hiệu năng."""
    return [[f"VT{1000 + k % 500}", k * 1440 // n] for k in range(n)]


def to_text(minute):
    """Có sẵn. 485 -> "08:05"."""
    return f"{minute // 60:02d}:{minute % 60:02d}"


def parse_time(text):
    """Đổi HH:MM thành số phút từ 00:00."""
    message = "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"

    if not isinstance(text, str):
        raise ValueError(message)

    text = text.strip()

    if re.fullmatch(r"\d{2}:\d{2}", text) is None:
        raise ValueError(message)

    hour = int(text[:2])
    minute = int(text[3:])

    if hour > 23 or minute > 59:
        raise ValueError(message)

    return hour * 60 + minute


def latest(logs, k):
    """Trả về k lượt gần nhất, mới nhất trước; không làm đổi logs."""
    return [log[:] for log in logs[-k:][::-1]]


def add_swipe(logs, card, time_text):
    """Kiểm tra dữ liệu rồi thêm lượt quẹt vào cuối nhật ký."""
    if not isinstance(card, str):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    card = card.strip().upper()

    if re.fullmatch(r"VT\d{4}", card) is None:
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    minute = parse_time(time_text)

    if logs and minute < logs[-1][1]:
        previous_time = to_text(logs[-1][1])
        raise ValueError(
            f"Giờ quẹt không được sớm hơn lượt trước ({previous_time})"
        )

    swipe = [card, minute]
    logs.append(swipe)
    return swipe


def count_card(logs, card):
    """Đếm số lượt quẹt của một thẻ, không phân biệt hoa thường."""
    card = str(card).strip().upper()
    count = 0

    for log in logs:
        if log[0].upper() == card:
            count += 1

    return count


def busiest_hour(logs):
    """Tìm giờ có nhiều lượt quẹt nhất; nếu hòa thì lấy giờ sớm hơn."""
    if not logs:
        return None, 0

    counts = [0] * 24

    for log in logs:
        hour = log[1] // 60
        counts[hour] += 1

    max_count = max(counts)
    busiest = counts.index(max_count)

    return busiest, max_count


def benchmark(sizes, number=10):
    """Đo thời gian trung bình một lần chạy hai thao tác."""
    results = []

    for n in sizes:
        logs = make_big_logs(n)

        count_time = timeit.timeit(
            lambda: count_card(logs, "VT1000"),
            number=number
        )

        busiest_time = timeit.timeit(
            lambda: busiest_hour(logs),
            number=number
        )

        count_ms = count_time * 1000 / number
        busiest_ms = busiest_time * 1000 / number

        results.append((n, count_ms, busiest_ms))

    return results