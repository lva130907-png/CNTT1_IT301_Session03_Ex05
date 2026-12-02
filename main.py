
"""Chương trình menu dòng lệnh nhật ký quẹt thẻ Viettel Tower. Chạy: python main.py"""
from quet_the import make_logs, to_text, latest, add_swipe, count_card, busiest_hour, benchmark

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
    """Chức năng 1: xem k lượt quẹt gần nhất."""
    try:
        k = int(input("Nhập số lượt cần xem: "))

        if k <= 0:
            raise ValueError

        result = latest(logs, k)

        for i, log in enumerate(result, start=1):
            print(f"{i}. {to_text(log[1])} | {log[0]}")

    except ValueError:
        print("Lỗi: Số lượt phải là số nguyên dương")


def add_menu(logs):
    """Chức năng 2: ghi lượt quẹt mới."""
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
    """Chức năng 3: menu tra cứu."""
    print("1. Đếm lượt quẹt theo mã thẻ")
    print("2. Tìm giờ đông nhất")

    choice = input("Chọn chức năng tra cứu: ")

    if choice == "1":
        card = input("Nhập mã thẻ cần tra cứu: ").strip().upper()
        total = count_card(logs, card)
        print(f"Thẻ {card} quẹt {total} lượt.")

    elif choice == "2":
        hour, total = busiest_hour(logs)

        if hour is None:
            print("Chưa có lượt quẹt nào.")
        else:
            print(
                f"Giờ đông nhất: {hour:02d}:00-{hour:02d}:59 "
                f"({total} lượt)."
            )

    else:
        print("Lựa chọn không hợp lệ.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian đo hiệu năng."""
    rows = benchmark(SIZES)

    print("n | đếm lượt một thẻ (ms) | giờ đông nhất (ms)")

    previous_count = None
    previous_busiest = None

    for n, count_ms, busiest_ms in rows:
        print(f"{n} | {count_ms:.4f} | {busiest_ms:.4f}", end="")

        if previous_count is not None:
            count_ratio = count_ms / previous_count
            busiest_ratio = busiest_ms / previous_busiest

            print(
                f" | tỷ lệ: {count_ratio:.2f} | {busiest_ratio:.2f}"
            )
        else:
            print()

        previous_count = count_ms
        previous_busiest = busiest_ms


def main():
    """Vòng lặp menu chính."""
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
