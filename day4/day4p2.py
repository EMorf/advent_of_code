from day4 import min_instructions


def solve(lines: list[str]) -> int:
    lines = "".join([line.strip() for line in lines if line.strip()])
    return(min_instructions(lines))


if __name__ == "__main__":
    with open("input.txt", encoding="utf-8") as f:
        print(solve(f.readlines()))