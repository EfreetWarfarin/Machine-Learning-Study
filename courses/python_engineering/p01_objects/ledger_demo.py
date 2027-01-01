"""P01 示例。比较购物清单的对象共享关系。"""

from copy import deepcopy


def compare_copies() -> dict[str, list[list[str]]]:
    """清单按货架分组。观察修改内层和外层容器各影响谁。"""
    basket = [["茶"], ["苹果"]]
    alias = basket
    shallow = basket.copy()
    isolated = deepcopy(basket)

    basket[0].append("咖啡")
    basket.append(["面包"])
    return {
        "原件": basket,
        "别名": alias,
        "浅拷贝": shallow,
        "深拷贝": isolated,
    }


# 课堂反例。故意保留可变默认值，观察两次调用共享的列表。
def make_receipt_printer():
    """每次调用外层函数都会重新定义一次内层函数。"""
    def print_receipt(item, items=[]):
        items.append(item)
        return items

    return print_receipt


def price_of(prices: dict[str, int], item: str) -> int:
    """未知商品和免费商品需要不同的处理。金额单位为分。"""
    try:
        cents = prices[item]
    except KeyError as error:
        raise ValueError(f"未登记的商品 {item!r}") from error
    if cents < 0:
        raise ValueError("价格不能为负")
    return cents


def main() -> None:
    for name, contents in compare_copies().items():
        print(name, contents)

    printer = make_receipt_printer()
    first = printer("茶")
    second = printer("苹果")
    print("第一张小票", first)
    print("两张小票引用同一对象", first is second)
    print("赠品单价", price_of({"试吃装": 0}, "试吃装"))
    try:
        price_of({}, "茶")
    except ValueError as error:
        print("预期的错误", error)


if __name__ == "__main__":
    main()
