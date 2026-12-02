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
    """Đổi HH:MM thành số phút từ 00:00; dữ liệu sai báo ValueError."""
    message = "Giờ quẹt phải có dạng HH:MM từ 00:00 đến 23:59"
    if not isinstance(text, str):
        raise ValueError(message)
    value = text.strip()
    if re.fullmatch(r"\d{2}:\d{2}", value) is None:
        raise ValueError(message)
    hour = int(value[:2])
    minute = int(value[3:])
    if hour > 23 or minute > 59:
        raise ValueError(message)
    return hour * 60 + minute


def latest(logs, k):
    """Trả về tối đa k lượt gần nhất, mới nhất trước; không làm đổi logs."""
    return [swipe[:] for swipe in logs[-k:]][::-1]


def add_swipe(logs, card, time_text):
    """Thêm lượt quẹt hợp lệ vào cuối nhật ký và trả về lượt mới."""
    if not isinstance(card, str):
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")
    normalized_card = card.strip().upper()
    if re.fullmatch(r"VT\d{4}", normalized_card) is None:
        raise ValueError("Mã thẻ phải gồm VT và 4 chữ số")

    minute = parse_time(time_text)
    if logs and minute < logs[-1][1]:
        previous_time = to_text(logs[-1][1])
        raise ValueError(
            f"Giờ quẹt không được sớm hơn lượt trước ({previous_time})"
        )

    swipe = [normalized_card, minute]
    logs.append(swipe)
    return swipe


def count_card(logs, card):
    """Đếm số lượt quẹt của một thẻ, không phân biệt chữ hoa/chữ thường."""
    target = card.strip().upper() if isinstance(card, str) else ""
    return sum(1 for swipe in logs if swipe[0].upper() == target)


def busiest_hour(logs):
    """Trả về (giờ đông nhất, số lượt); hòa chọn giờ sớm hơn."""
    counts = [0] * 24
    for _, minute in logs:
        counts[minute // 60] += 1

    if not logs:
        return None, 0

    busiest = 0
    for hour in range(1, 24):
        if counts[hour] > counts[busiest]:
            busiest = hour
    return busiest, counts[busiest]


def benchmark(sizes, number=10):
    """Đo thời gian trung bình một lần gọi hai thao tác trên dữ liệu lớn."""
    results = []
    for n in sizes:
        logs = make_big_logs(n)
        count_seconds = timeit.timeit(
            lambda: count_card(logs, "VT1000"), number=number
        )
        busiest_seconds = timeit.timeit(
            lambda: busiest_hour(logs), number=number
        )
        count_ms = count_seconds / number * 1000
        busiest_ms = busiest_seconds / number * 1000
        results.append((n, count_ms, busiest_ms))
    return results
