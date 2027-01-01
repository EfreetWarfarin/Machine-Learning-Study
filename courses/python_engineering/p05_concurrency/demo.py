from queue import Full, Queue
from threading import Thread


def print_shop(jobs, capacity):
    pending = Queue(capacity)
    rejected, printed = [], []
    # 模拟开店前集中投稿，让满队列可重复出现
    for job in jobs:
        try:
            pending.put_nowait(job)
        except Full:
            rejected.append(job)

    def worker():
        # 私有哨兵按 FIFO 排在已接收任务之后
        for job in iter(pending.get, stop):
            printed.append(job)

    stop = object()
    thread = Thread(target=worker)
    thread.start()
    pending.put(stop)
    thread.join()
    return printed, rejected


if __name__ == "__main__":
    print(print_shop("ABC", 2))
