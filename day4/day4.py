def min_instructions(barcode: str) -> int:
    n = len(barcode)
    for period in range(1, n + 1):
        buckets: list[str | None] = [None] * period
        valid = True
        for idx, ch in enumerate(barcode):
            if ch == "?":
                continue
            slot = idx % period
            if buckets[slot] is None:
                buckets[slot] = ch
            elif buckets[slot] != ch:
                valid = False
                break
        if valid:
            return period
    return n


def solve(lines: list[str]) -> int:
    return sum(min_instructions(line.strip()) for line in lines if line.strip())


if __name__ == "__main__":
    with open("input.txt", encoding="utf-8") as f:
        print(solve(f.readlines()))