"""P02 示例。账单只依赖折扣规则和输出端的行为。"""

from abc import ABC, abstractmethod
from io import StringIO
from typing import TextIO


class PriceRule(ABC):
    """输入和输出均为非负整数，金额单位为分。"""

    @abstractmethod
    def due(self, cents: int, *, member: bool) -> int:
        """计算应付金额。"""


class FullPrice(PriceRule):
    def due(self, cents: int, *, member: bool) -> int:
        return cents


class MemberPrice(PriceRule):
    def due(self, cents: int, *, member: bool) -> int:
        # 会员九折，按分向下取整。
        return cents * 9 // 10 if member else cents


class Invoice:
    """构造时注入规则，写入时借用调用方拥有的输出端。"""

    def __init__(self, rule: PriceRule):
        self.rule = rule

    def write(self, cents: int, sink: TextIO, *, member: bool = False) -> int:
        if cents < 0:
            raise ValueError("金额不能为负")
        amount = self.rule.due(cents, member=member)
        if not 0 <= amount <= cents:
            raise ValueError("规则返回的金额越界")
        sink.write(f"{amount} 分\n")
        return amount


def main() -> None:
    for rule in (FullPrice(), MemberPrice()):
        invoice = Invoice(rule)
        emit = invoice.write  # 保存绑定方法，尚未发生写入。
        sink = StringIO()  # 用内存文本流做实验，不写入磁盘。
        try:
            amount = emit(125, sink, member=True)
            print(type(rule).__name__, amount, sink.getvalue().strip())
        finally:
            sink.close()  # 创建者负责释放，异常时也执行。
        print("已关闭", sink.closed)


if __name__ == "__main__":
    main()
