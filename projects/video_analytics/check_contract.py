"""双源任务的黑盒检查。仅运行学习者自己信任的本地适配器。"""

import argparse
import importlib.util
import json
from pathlib import Path
from unittest.mock import Mock, call

ROOT = Path(__file__).resolve().parent


def require(ok, detail):
    if not ok:
        raise AssertionError(detail)


def parse_sources(text):
    # 保留原始键值对，避免解析时同名 ID 被覆盖。
    pairs = json.loads(text, object_pairs_hook=tuple)
    require(isinstance(pairs, tuple) and len(pairs) == 2, "需要两个来源")
    require(len(dict(pairs)) == 2, "来源 ID 必须不同")
    for key, seq in pairs:
        require(key.strip(), "来源 ID 不能为空")
        require(isinstance(seq, list) and len(seq) == 2, f"{key} 需要两条序号")
        require(all(type(n) is int and n >= 0 for n in seq), "序号须为非负整数")
        require(seq[1] > seq[0], f"{key} 的序号没有递增")
    return dict(pairs)


def probe(key, numbers):
    """只提供调用探针和固定输出，便于从外部检查资源使用次数。"""
    item = Mock(spec_set=["open", "read", "close"], name=key)
    item.open.return_value = item.close.return_value = None
    item.read.side_effect = [
        {"source_id": key, "seq": n} for n in numbers
    ]
    return item


def check_calls(item, *expected):
    require(item.mock_calls == list(expected),
            f"{item!r} 预期调用 {list(expected)}，实际 {item.mock_calls}")


def check_frames(actual, expected):
    require(isinstance(actual, dict), "读取结果需要按来源 ID 标识")
    require(actual == expected, f"预期 {expected!r}，实际 {actual!r}")


def registered(manager, data):
    items = {}
    for key, numbers in data.items():
        items[key] = probe(key, numbers)
        manager.register(key, items[key])
    manager.open_all()
    for item in items.values():
        check_calls(item, call.open())
    return items


def empty(manager, data, policy):
    check_frames(manager.read_all(), {})
    manager.close()


def two_rounds(manager, data, policy):
    items = registered(manager, data)
    for i in range(2):
        result = manager.read_all()
        expected = {k: {"source_id": k, "seq": seq[i]} for k, seq in data.items()}
        check_frames(result, expected)
    manager.close()
    for item in items.values():
        check_calls(item, call.open(), call.read(), call.read(), call.close())


def duplicate(manager, data, policy):
    key = next(iter(data))
    original = registered(manager, {key: data[key]})[key]
    new_number = max(data[key]) + 10
    new = probe(key, [new_number])
    result = manager.register(key, new)
    if result is False:
        check_calls(original, call.open())
        check_calls(new)
        active, number = original, data[key][0]
    elif result == "replaced":
        check_calls(original, call.open(), call.close())
        active, number = new, new_number
        if not new.open.called:
            manager.open_all()
    else:
        raise AssertionError("重复注册必须明确拒绝或显式替换")
    check_frames(manager.read_all(), {key: {"source_id": key, "seq": number}})
    manager.close()
    check_calls(active, call.open(), call.read(), call.close())
    if result is False:
        check_calls(new)
    else:
        check_calls(original, call.open(), call.close())


def missing(manager, data, policy):
    items = registered(manager, data)
    require(manager.remove("missing-" + max(data)) is False, "缺失 ID 应返回 False")
    check_frames(manager.read_all(),
                 {k: {"source_id": k, "seq": s[0]} for k, s in data.items()})
    manager.close()
    for item in items.values():
        check_calls(item, call.open(), call.read(), call.close())


def removed(manager, data, policy):
    items = registered(manager, data)
    gone, live = data
    require(manager.remove(gone) is True, "成功移除应返回 True")
    check_calls(items[gone], call.open(), call.close())
    require(manager.remove(gone) is False, "再次移除应返回 False")
    check_frames(manager.read_all(), {live: {"source_id": live, "seq": data[live][0]}})
    manager.close()
    check_calls(items[gone], call.open(), call.close())
    check_calls(items[live], call.open(), call.read(), call.close())


def read_error(manager, data, policy):
    items = registered(manager, data)
    bad, good = data
    items[bad].read.side_effect = OSError("模拟断流")
    try:
        if policy == "isolate":
            check_frames(manager.read_all(),
                         {good: {"source_id": good, "seq": data[good][0]}})
        else:
            try:
                manager.read_all()
            except OSError:
                pass
            else:
                raise AssertionError("声明传播错误，实际未抛出 OSError")
    finally:
        manager.close()
    check_calls(items[bad], call.open(), call.read(), call.close())
    if policy == "propagate" and not items[good].read.called:
        check_calls(items[good], call.open(), call.close())
    else:
        check_calls(items[good], call.open(), call.read(), call.close())


def close_twice(manager, data, policy):
    items = registered(manager, data)
    manager.close()
    for item in items.values():
        check_calls(item, call.open(), call.close())
    manager.close()
    for item in items.values():
        check_calls(item, call.open(), call.close())


CASES = {
    "空管理器": empty,
    "双源连续读取": two_rounds,
    "重复 ID": duplicate,
    "缺失 ID": missing,
    "已移除来源": removed,
    "单路断流": read_error,
    "重复关闭": close_twice,
}


def load_adapter(path):
    spec = importlib.util.spec_from_file_location("learner_adapter", path)
    if spec is None or spec.loader is None:
        raise ValueError("无法加载适配器")
    module = importlib.util.module_from_spec(spec)
    # dataclass 等工具可能按模块名查找类型。
    import sys
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    require(callable(getattr(module, "create", None)), "缺少 create()")
    require(getattr(module, "READ_POLICY", None) in ("isolate", "propagate"),
            "请声明 READ_POLICY")
    return module


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--samples", action="store_true", help="只验证输入样例")
    group.add_argument("--adapter", default="submission.py", help="项目内的适配器文件")
    args = parser.parse_args(argv)
    try:
        data = parse_sources((ROOT / "samples" / "two_sources.json").read_text(encoding="utf-8"))
        if args.samples:
            print(f"样例有效，共 {len(data)} 路。未运行学习者实现。")
            return 0
        path = (ROOT / args.adapter).resolve()
        if not path.is_relative_to(ROOT) or path.suffix != ".py":
            raise ValueError("适配器须为项目内的 Python 文件")
        if not path.is_file():
            print(f"尚未提交 {path.name}，未运行契约检查。")
            return 2
        module = load_adapter(path)
    except (Exception, SystemExit) as exc:
        print(f"准备失败 {type(exc).__name__}  {exc}")
        return 2

    failed = 0
    for name, check in CASES.items():
        try:
            check(module.create(), data, module.READ_POLICY)
        except (Exception, SystemExit) as exc:
            failed += 1
            print(f"失败  {name}  {type(exc).__name__}  {exc}")
        else:
            print(f"通过  {name}")
    print(f"公开契约通过 {len(CASES) - failed}/{len(CASES)}。另需独立测试与讲解。")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
