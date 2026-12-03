import importlib.util
import argparse
import sys


def main():
    parser = argparse.ArgumentParser(prog="aoc runner")
    parser.add_argument("-v", "--verbose", action="store_true")  # on/off flag
    parser.add_argument("day")  # option that takes a value
    parser.add_argument("part")  # option that takes a value
    parser.add_argument("filename", help="input filename within the day folder, or - for stdin")
    args = parser.parse_args()

    if args.filename == "-":
        content = sys.stdin.read()
    else:
        with open(args.day + "/" + args.filename) as f:
            content = f.read()

    day_module = load_module(f"{args.day}/{args.day}.py", "day")
    if args.part == "part1":
        day_module.part1(content, args.verbose)
    elif args.part == "part2":
        day_module.part2(content, args.verbose)
    else:
        print(f"Unknown part: {args.part}")
        sys.exit(1)


def load_module(source, module_name: str):
    """
    reads file source and loads it as a module

    :param source: file to load
    :param module_name: name of module to register in sys.modules
    :return: loaded module
    """

    spec = importlib.util.spec_from_file_location(module_name, source)
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    spec.loader.exec_module(module)

    return module


if __name__ == "__main__":
    main()
