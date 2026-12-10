"""So sánh move_all_to_backup bản AI và bản sửa bằng timeit.
Chạy: python do_thoi_gian.py
"""
from collections import deque
from statistics import median
from timeit import repeat


def move_ai(waiting):
    # Cách cũ của AI: chuyển deque thành list rồi pop(0) liên tục.
    queue = list(waiting)
    moved = []
    while queue:
        moved.append(queue.pop(0))
    waiting.clear()
    return moved


def move_fixed(waiting):
    # Cách sửa: lấy trực tiếp đầu deque bằng popleft().
    moved = []
    while waiting:
        moved.append(waiting.popleft())
    return moved


def measure(function, n, repeat_count=3):
    samples = repeat(
        lambda: function(deque(range(n))),
        number=1,
        repeat=repeat_count,
    )
    return median(samples) * 1000


if __name__ == "__main__":
    print("n | Bản AI (ms) | Bản sửa (ms)")
    for n in (25_000, 50_000, 100_000):
        old_ms = measure(move_ai, n)
        new_ms = measure(move_fixed, n)
        print(f"{n:,} | {old_ms:.3f} | {new_ms:.3f}")
