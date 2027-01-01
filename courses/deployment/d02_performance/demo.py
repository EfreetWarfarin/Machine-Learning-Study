from math import ceil
from time import perf_counter_ns


def nearest(samples, q):
    if not samples or not 0 < q <= 1:
        raise ValueError("invalid sample or quantile")
    # 最近秩从 1 计数，列表从 0 计数
    return sorted(samples)[ceil(q * len(samples)) - 1]


if __name__ == "__main__":
    print("synthetic ms", nearest([2] * 19 + [80], .95))
    data = list(range(500, 0, -1))
    sorted(data)
    elapsed = []
    for _ in range(100):
        start = perf_counter_ns()
        sorted(data)
        elapsed.append(perf_counter_ns() - start)
    print("sort ns", nearest(elapsed, .95))
