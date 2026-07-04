#!/usr/bin/env python3
import argparse
import shutil
from pathlib import Path


REQUIRED_DIRS = [
    "01-采集/inbox",
    "01-采集/transcripts",
    "01-采集/failed",
    "02-选题/每日初筛",
    "02-选题/待确认",
    "02-选题/已确认",
    "03-内容制作/小红书",
    "03-内容制作/公众号",
    "03-内容制作/短视频",
    "04-发布与复盘/发布记录",
    "04-发布与复盘/数据复盘",
    "04-发布与复盘/流程回放",
    "05-知识库/wiki",
    "06-项目联动",
    "07-参考规则",
    "99-历史归档",
]


def copy_tree(src: Path, dst: Path, force: bool) -> None:
    for item in src.rglob("*"):
        rel = item.relative_to(src)
        target = dst / rel
        if item.is_dir():
            target.mkdir(parents=True, exist_ok=True)
            continue
        if target.exists() and not force:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(item, target)


def main() -> int:
    parser = argparse.ArgumentParser(description="Bootstrap an AI self-media studio workspace.")
    parser.add_argument("--target", required=True, help="Target studio directory.")
    parser.add_argument("--force", action="store_true", help="Overwrite existing template files.")
    args = parser.parse_args()

    target = Path(args.target).resolve()
    template = Path(__file__).resolve().parents[1] / "assets" / "studio-template"

    target.mkdir(parents=True, exist_ok=True)
    for rel in REQUIRED_DIRS:
        (target / rel).mkdir(parents=True, exist_ok=True)

    copy_tree(template, target, args.force)
    print(f"Bootstrapped studio workspace: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
