from contextlib import closing
from functools import wraps
from io import StringIO


def prefix(unit):
    # 每次工厂调用保留自己的单位绑定
    def decorate(fn):
        @wraps(fn)
        def display(*args, **kwargs):
            return unit + str(fn(*args, **kwargs))
        return display
    return decorate


@prefix("¥")
def price(n, *, rate=2):
    return n * rate


def catalog(stream):
    # 每次请求才解析一行，流由调用方管理
    for line in stream:
        yield price(int(line), rate=3)


if __name__ == "__main__":
    with closing(StringIO("2\n5")) as stream:
        it = catalog(stream)
        print(next(it), list(it), list(it))
    print(stream.closed)
