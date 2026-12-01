"""Do thoi gian sorted va minh hoa tinh on dinh cua Timsort."""
import random
import timeit


def measure_sorted():
    """Do sorted tren 200.000 so voi bon dang du lieu."""
    random.seed(301)
    random_values = [random.randint(0, 1_000_000) for _ in range(200_000)]
    ascending = list(range(200_000))
    descending = list(reversed(ascending))
    almost_sorted = ascending[:]
    for index in range(0, 200_000, 100):
        first = index
        second = min(index + 1, 199_999)
        almost_sorted[first], almost_sorted[second] = almost_sorted[second], almost_sorted[first]

    datasets = [
        ("Ngẫu nhiên", random_values),
        ("Đã xếp", ascending),
        ("Xếp ngược", descending),
        ("Đã xếp, đảo 1%", almost_sorted),
    ]
    for label, values in datasets:
        elapsed = timeit.timeit(lambda: sorted(values), number=1) * 1000
        print(f"{label}: {elapsed:.2f} ms")


def show_stability():
    """Lap danh sach bang diem; sorted on dinh giu thu tu dang ky."""
    players = [
        ["A", 100],
        ["B", 90],
        ["C", 100],
    ]
    ranked = sorted(players, key=lambda player: -player[1])
    print("Ví dụ ổn định:", " ".join(player[0] for player in ranked))


if __name__ == "__main__":
    measure_sorted()
    show_stability()
