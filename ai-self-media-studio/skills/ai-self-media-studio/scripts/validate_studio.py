#!/usr/bin/env python3
import argparse
from pathlib import Path


REQUIRED_FILES = [
    "AGENTS.md",
    "WORKFLOW.md",
    "NOW.md",
    "01-采集/README.md",
    "02-选题/README.md",
    "03-内容制作/README.md",
    "07-参考规则/README.md",
    "07-参考规则/全平台信息源池.md",
    "07-参考规则/低Token实时采集方案.md",
    "07-参考规则/公众号信息源.md",
    "07-参考规则/信息来源规则-正式版.md",
    "07-参考规则/选题映射规则-正式版.md",
]

REQUIRED_DIRS = [
    "01-采集/inbox",
    "01-采集/transcripts",
    "02-选题/每日初筛",
    "02-选题/待确认",
    "02-选题/已确认",
    "03-内容制作/小红书",
    "03-内容制作/公众号",
    "03-内容制作/短视频",
    "04-发布与复盘/发布记录",
    "05-知识库",
    "07-参考规则",
]


def read_utf8(path: Path) -> tuple[bool, str]:
    try:
        text = path.read_text(encoding="utf-8")
    except Exception as exc:
        return False, str(exc)
    if not text.strip():
        return False, "empty file"
    return True, ""


def main() -> int:
    parser = argparse.ArgumentParser(description="Validate an AI self-media studio workspace.")
    parser.add_argument("--target", required=True, help="Target studio directory.")
    args = parser.parse_args()

    root = Path(args.target).resolve()
    failures: list[str] = []

    for rel in REQUIRED_DIRS:
        if not (root / rel).is_dir():
            failures.append(f"missing directory: {rel}")

    for rel in REQUIRED_FILES:
        path = root / rel
        if not path.is_file():
            failures.append(f"missing file: {rel}")
            continue
        ok, err = read_utf8(path)
        if not ok:
            failures.append(f"UTF-8 read failed: {rel}: {err}")

    if failures:
        print("Studio validation failed:")
        for failure in failures:
            print(f"- {failure}")
        return 1

    print(f"Studio validation passed: {root}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
