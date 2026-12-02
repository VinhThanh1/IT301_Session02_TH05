"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""
from quet_the import (
    make_logs,
    to_text,
    latest,
    add_swipe,
    count_card,
    busiest_hour,
    benchmark,
)

SIZES = (20000, 40000, 80000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== VIETTEL TOWER - NHẬT KÝ QUẸT THẺ =====")
    print("1. Xem các lượt quẹt gần nhất")
    print("2. Ghi lượt quẹt mới")
    print("3. Tra cứu")
    print("4. Đo hiệu năng")
    print("5. Thoát")


def latest_menu(logs):
    """Chức năng 1: hỏi số lượt k và in các lượt gần nhất."""
    raw_k = input("Nhập số lượt cần xem: ").strip()
    try:
        k = int(raw_k)
        if k <= 0:
            raise ValueError
    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")
        return

    for index, (card, minute) in enumerate(latest(logs, k), start=1):
        print(f"{index}. {to_text(minute)} | {card}")


def add_menu(logs):
    """Chức năng 2: hỏi mã thẻ, giờ quẹt; in kết quả hoặc lỗi."""
    card = input("Nhập mã thẻ: ")
    time_text = input("Nhập giờ quẹt (HH:MM): ")
    try:
        swipe = add_swipe(logs, card, time_text)
        print(
            f"Đã ghi lượt {swipe[0]} lúc {to_text(swipe[1])}. "
            f"Tổng {len(logs)} lượt."
        )
    except ValueError as error:
        print(f"Lỗi: {error}")


def search_menu(logs):
    """Chức năng 3, menu phụ: đếm lượt của thẻ hoặc tìm giờ đông nhất."""
    print("\n--- TRA CỨU ---")
    print("1. Số lượt của một thẻ")
    print("2. Giờ đông nhất")
    choice = input("Chọn: ").strip()

    if choice == "1":
        card = input("Nhập mã thẻ: ").strip()
        total = count_card(logs, card)
        print(f"Thẻ {card.upper()} quẹt {total} lượt.")
    elif choice == "2":
        hour, total = busiest_hour(logs)
        if hour is None:
            print("Chưa có lượt quẹt nào.")
        else:
            print(f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 với {total} lượt.")
    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in thời gian đo và tỉ lệ so với kích thước trước."""
    results = benchmark(SIZES)
    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")
    previous_count = None
    previous_busy = None

    for n, count_ms, busy_ms in results:
        count_text = f"{count_ms:.2f}"
        busy_text = f"{busy_ms:.2f}"
        if previous_count is not None:
            count_ratio = count_ms / previous_count if previous_count else 0
            busy_ratio = busy_ms / previous_busy if previous_busy else 0
            count_text += f" (x{count_ratio:.2f})"
            busy_text += f" (x{busy_ratio:.2f})"
        print(f"{n} | {count_text} | {busy_text}")
        previous_count = count_ms
        previous_busy = busy_ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    logs = make_logs()
    while True:
        show_menu()
        choice = input("Chọn chức năng: ").strip()

        if choice == "1":
            latest_menu(logs)
        elif choice == "2":
            add_menu(logs)
        elif choice == "3":
            search_menu(logs)
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã lưu nhật ký. Tạm biệt!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
