#!/usr/bin/env python3
"""Initialize an empty Markdown knowledge base at a specific local path."""

import argparse
import sys
from pathlib import Path


class TargetConflict(Exception):
    """The requested location is already occupied."""


def starter_files(name):
    return {
        "SOURCE_OF_TRUTH.md": f"""# {name}

## 开始查找

首批知识条目完成后，将条目链接放在这里。

## 目录与入口

- [来源索引](来源索引.md)记录原文位置、归属和处理状态。
- `00-收件箱/`接收准备整理的资料。
- `01-知识条目/`存放能够回到原文的知识条目。
- [Agent 使用规则](AGENTS.md)说明整理、检索和交付边界。

## 事实与版本

原文是出处。条目记录当前可复用的理解、适用边界和复核状态。存在多个版本或不同说法时，保留来源与日期，有依据后再指定主版本。
""",
        "AGENTS.md": """# 知识库使用规则

1. 先读 [知识库导航](SOURCE_OF_TRUTH.md)，再找条目和证据。
2. 新资料先登记到 [来源索引](来源索引.md) 并分配稳定 ID。原文按只读证据处理。
3. 根据资料提取问题、概念、观点、案例或方案。每个正式条目有原文定位、适用边界和复核状态。
4. 同义且条件相同的知识归到主条目。保留有实质差异的版本、冲突和各自出处。
5. 检索时给出能定位的出处，区分原文、判断与推断。缺少证据时记录待复核问题。
6. 只在获准的范围内写入。按用户指定的对象、用途和权限交付资料。
""",
        "来源索引.md": """# 来源索引

每份来源分配一个稳定 ID，例如 `SRC-0001`。把原文位置、作者或说话者、日期、类型和处理状态记在同一行。缺项填「待核验」。

| 来源 ID | 标题 | 作者或说话者 | 日期 | 类型 | 原文位置 | 处理状态 |
| --- | --- | --- | --- | --- | --- | --- |
""",
    }


def initialize(requested_root, name):
    # Resolve the parent without following a final symlink at the target.
    root = requested_root.parent.resolve() / requested_root.name
    if root.is_symlink() or (root.exists() and not root.is_dir()):
        raise TargetConflict(f"目标是文件或符号链接，请选择新位置：{root}")
    if root.exists() and any(root.iterdir()):
        raise TargetConflict(f"目标目录已有内容，请选择新位置：{root}")

    root.mkdir(parents=True, exist_ok=True)
    created = []
    try:
        for directory in ("00-收件箱", "01-知识条目"):
            path = root / directory
            path.mkdir()
            created.append(path)
        for filename, content in starter_files(name).items():
            path = root / filename
            with path.open("x", encoding="utf-8", newline="\n") as note:
                created.append(path)
                note.write(content)
    except OSError:
        # Clean up only entries created by this invocation.
        for path in reversed(created):
            try:
                if path.is_dir():
                    path.rmdir()
                else:
                    path.unlink()
            except OSError:
                pass
        raise

    return root


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--root", required=True, type=Path, help="目标根目录")
    parser.add_argument("--name", required=True, help="知识库名称")
    args = parser.parse_args()
    name = args.name.strip()
    if not name or "\n" in name or "\r" in name:
        parser.error("知识库名称须为非空单行文字。")
    if not args.root.is_absolute() or args.root.name in {"", ".."}:
        parser.error("请提供专用知识库目录的绝对路径。")

    try:
        root = initialize(args.root, name)
    except TargetConflict as error:
        print(error, file=sys.stderr)
        return 2
    except (OSError, RuntimeError) as error:
        print(f"建库失败：{error}", file=sys.stderr)
        return 1
    print(root)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
