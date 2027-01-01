"""读取各课程的日志表。只更新导航，不写课程日志和个人成绩。"""

import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
COURSES = {
    "machine_learning": "机器学习",
    "python_engineering": "Python 与软件工程",
    "deep_learning_extensions": "深度学习进阶",
    "deployment": "模型部署与服务化",
}
MODULE = re.compile(r"(?:M01-|ML02-|DL03-|E04-|[PVD])\d{2}")
STATES = {"待开始", "进行中", "完成"}


def entries(log):
    """两种表格的列数不同，按表头找状态，忽略下面的交互记录。"""
    column = None
    for line in log.split("## 学习记录", 1)[0].splitlines():
        if not line.startswith("|"):
            continue
        cells = [s.strip() for s in line.strip().strip("|").split("|")]
        if cells[0] == "编号":
            column = cells.index("状态")
        elif MODULE.fullmatch(cells[0]):
            if column is None or len(cells) <= column or cells[column] not in STATES:
                raise ValueError(f"{cells[0]} 缺少合法状态")
            yield cells[0], cells[1], cells[column]


def target(course, code):
    if course.name == "machine_learning":
        number = code[-2:]
        stage = code.split("-")[0][-2:]
        pattern = f"{stage}_*/{number}_*"
        pattern += "/README.md" if stage == "04" else ".ipynb"
        matches = list(course.glob(pattern))
        if len(matches) != 1:
            raise ValueError(f"{code} 应当对应一份讲义，实际匹配 {matches}")
        return matches[0].relative_to(ROOT).as_posix()
    folder = {"P01": "p01_objects", "P02": "p02_interfaces"}.get(code)
    path = (course / folder if folder else course) / "README.md"
    anchor = "" if folder else "#" + code.lower()
    if not path.is_file() or (anchor and f'id="{anchor[1:]}"' not in path.read_text(encoding="utf-8")):
        raise ValueError(f"{code} 缺少讲义或锚点")
    return path.relative_to(ROOT).as_posix() + anchor


def render():
    summary, details, seen = [], [], set()
    active = 0
    for slug, title in COURSES.items():
        course = ROOT / "courses" / slug
        prefix = course.relative_to(ROOT).as_posix()
        log = (course / "study_log.md").read_text(encoding="utf-8")
        rows = list(entries(log))
        current = [row for row in rows if row[2] == "进行中"]
        if not rows or len(current) > 1:
            raise ValueError(f"{title} 进度表缺失或同时进行的模块过多")
        active += len(current)
        done = sum(state == "完成" for _, _, state in rows)
        now = "无"
        details += [f"## {title}", "", "| 模块 | 学习材料 | 状态 |", "|---|---|---|"]
        for code, label, state in rows:
            if code in seen:
                raise ValueError(f"重复的模块编号 {code}")
            seen.add(code)
            link = target(course, code)
            if state == "进行中":
                now = f"[{code} {label}]({link})"
            details.append(f"| {code} | [{label}]({link}) | {state} |")
        details.append("")
        summary.append(f"| [{title}]({prefix}/README.md) | {now} | {done}/{len(rows)} | [日志]({prefix}/study_log.md) |")
    if active > 2:
        raise ValueError("全项目同时进行的课程超过两条")
    return "\n".join([
        "# 学习索引", "",
        "[总入口](README.md) · [先修与下一步](Syllabus.md) · [视频项目](projects/video_analytics/README.md) · [独立考核](assessments/README.md)", "",
        "由各课日志生成。完成数按模块统计，包含选修，不代表必修学时。暂停中的模块沿用进行中状态。", "",
        "| 课程 | 进行中 | 完成数 | 学习记录 |", "|---|---|---:|---|", *summary, "",
        "从仓库根目录运行 `python3.11 tools/learning_index.py` 刷新，附加 `--check` 可只检查差异。", "",
        *details,
    ])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="只检查索引与日志是否同步")
    args = parser.parse_args()
    path = ROOT / "learning_index.md"
    expected = render()
    if args.check:
        if not path.exists() or path.read_text(encoding="utf-8") != expected:
            parser.error("索引尚未更新，请运行 python3.11 tools/learning_index.py")
        print("索引与学习日志一致")
    else:
        path.write_text(expected, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    main()
