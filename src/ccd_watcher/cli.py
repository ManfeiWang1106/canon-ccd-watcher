"""命令行入口（占位）：后续接入单次运行 / 定时轮询。"""

import argparse


def main() -> None:
    parser = argparse.ArgumentParser(description="Canon CCD Camera Watcher")
    parser.add_argument(
        "--once",
        action="store_true",
        help="执行一轮抓取与检查（尚未实现）",
    )
    args = parser.parse_args()
    if args.once:
        # TODO: 调用 scheduler 或 orchestration 层
        print("占位：单次运行尚未实现。")
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
