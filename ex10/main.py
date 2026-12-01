"""Chương trình menu dòng lệnh bảng xếp hạng Liên Quân. Chạy: python main.py"""
from xep_hang import make_players, top_fast, rank_fast, find_player, apply_match, benchmark

SIZES = (500, 1000, 2000)


def show_menu():
    """Có sẵn. In menu chính."""
    print()
    print("===== GARENA LIÊN QUÂN - BẢNG XẾP HẠNG MÙA 30 =====")
    print("1. Xem top k")
    print("2. Cập nhật điểm sau trận")
    print("3. Tra cứu hạng")
    print("4. Đo so sánh bản cũ và bản mới")
    print("5. Thoát")


def top_menu(players):
    """Chức năng 1: hỏi k (số nguyên dương), in top k "<hạng>. <tên> - <điểm> điểm"."""
    text = input("Số người: ").strip()
    try:
        k = int(text)
    except ValueError:
        print("Lỗi: Số người phải là số nguyên dương")
        return
    if k <= 0:
        print("Lỗi: Số người phải là số nguyên dương")
        return

    for rank, player in enumerate(top_fast(players, k), start=1):
        print(f"{rank}. {player[0]} - {player[1]} điểm")


def match_menu(players):
    """Chức năng 2: hỏi tên và điểm trận; in điểm mới và hạng mới, hoặc "Lỗi: <thông báo>"."""
    name = input("Tên người chơi: ").strip()
    delta_text = input("Điểm trận (+/-): ").strip()
    try:
        player = apply_match(players, name, delta_text)
    except ValueError as error:
        print(f"Lỗi: {error}")
        return

    rank = rank_fast(players, player[0])
    print(f"{player[0]} có {player[1]} điểm, hạng {rank}/{len(players)}.")


def benchmark_menu():
    """Chức năng 4: in bảng thời gian tra hạng của bản cũ và bản mới với n = 500, 1.000, 2.000."""
    rows = benchmark(SIZES)
    print("n | bản cũ (ms) | bản mới (ms)")
    previous_old = None
    previous_new = None
    for n, old_ms, new_ms in rows:
        old_text = f"{old_ms:.1f}" if old_ms >= 0.05 else f"{old_ms:.2f}"
        new_text = f"{new_ms:.2f}" if new_ms < 100 else f"{new_ms:.1f}"
        if previous_old is not None:
            old_ratio = old_ms / previous_old
            new_ratio = new_ms / previous_new
            old_text += f" (x{old_ratio:.1f})"
            new_text += f" (x{new_ratio:.1f})"
        print(f"{n} | {old_text} | {new_text}")
        previous_old = old_ms
        previous_new = new_ms


def main():
    """Vòng lặp menu: đọc lựa chọn 1-5; lựa chọn sai in thông báo và hỏi lại."""
    players = make_players()
    while True:
        show_menu()
        choice = input("Chọn chức năng (1-5): ").strip()
        if choice == "1":
            top_menu(players)
        elif choice == "2":
            match_menu(players)
        elif choice == "3":
            name = input("Tên người chơi: ").strip()
            rank = rank_fast(players, name)
            if rank is None:
                print(f"Không có người chơi {name}")
            else:
                player = find_player(players, name)
                print(f"Hạng của {player[0]}: {rank}/{len(players)} ({player[1]} điểm).")
        elif choice == "4":
            benchmark_menu()
        elif choice == "5":
            print("Đã khóa bảng xếp hạng. GG!")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")


if __name__ == "__main__":
    main()
