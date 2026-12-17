import argparse
import random
import tracemalloc
from collections.abc import Callable
from datetime import datetime, timedelta

LEVELS = ("DEBUG", "INFO", "WARNING", "ERROR")
SOURCES = ("auth", "db", "api", "payment", "cache")
MESSAGES = (
    "token expired",
    "connection timeout",
    "too many connections",
    "something went wrong",
    "other issue",
)
time = datetime.now()


def generate_row_log(t: int) -> str:
    ts = (time + timedelta(seconds=t)).isoformat(timespec="seconds")
    level = random.choice(LEVELS)
    source = random.choice(SOURCES)
    msg = random.choice(MESSAGES)

    if random.randrange(100) == 0:
        match random.randrange(6):
            case 0:
                return f"{ts} {source}: {msg}\n"
            case 1:
                return f"{ts} {level[0:3]} {source}: {msg}\n"
            case 2:
                return f"{ts} ALARM {source}: {msg}\n"
            case 3:
                return f"2026-13-45T99:99:99 {level} {source}: {msg}\n"
            case 4:
                return "\n"
            case _:
                return "trash\n"
    else:
        return f"{ts} {level} {source}: {msg}\n"


def generate_log(file_path: str, max_size: int = 1024) -> None:
    current_size = 0
    lines: list[str] = []
    time_shift = 0
    byte_max_size = max_size * 1024**2
    with open(file_path, "w", encoding="utf-8") as f:
        while current_size < byte_max_size:
            lines.append(generate_row_log(time_shift))
            time_shift += 1
            if len(lines) >= 10_000:
                batch_size = f.write("".join(lines))
                lines = []
                current_size += batch_size


def count_errors_readlines(file_path: str) -> int:
    error_lines = 0
    with open(file_path, "r", encoding="utf-8") as f:
        for line in f.readlines():  # noqa: FURB129 — loads the whole file on purpose, to compare memory
            if "ERROR" in line:
                error_lines += 1
    return error_lines


def count_errors_generator(file_path: str) -> int:
    with open(file_path, "r", encoding="utf-8") as f:
        return sum(1 for line in f if "ERROR" in line)


def measure(func: Callable[[str], int], file_path: str) -> tuple[int, int]:
    tracemalloc.start()
    result = func(file_path)
    _, peak = tracemalloc.get_traced_memory()
    tracemalloc.stop()
    return result, peak


def main() -> None:
    parser = argparse.ArgumentParser(prog="task5-logs")
    sub = parser.add_subparsers(dest="command", required=True)

    generate = sub.add_parser("generate", help="generate a log file")
    generate.add_argument("path")
    generate.add_argument("size", type=int)

    count = sub.add_parser("count", help="count errors in the log file")
    count.add_argument("path")

    args = parser.parse_args()

    if args.command == "generate":
        generate_log(args.path, args.size)
        print(f"created {args.path} with size {args.size}MB")
    elif args.command == "count":
        error_count, peak = measure(count_errors_readlines, args.path)
        print(
            f"error lines {error_count} in file {args.path}. peak readlines {peak / 1024**2:.1f} MB"
        )
        error_count, peak = measure(count_errors_generator, args.path)
        print(
            f"error lines {error_count} in file {args.path}. peak generator {peak / 1024**2:.1f} MB"
        )


if __name__ == "__main__":
    main()
