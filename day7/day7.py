import re
from dataclasses import dataclass
from typing import Union
import matplotlib.pyplot as plt


@dataclass(frozen=True)
class AbsolutePos:
    target: str
    x: int
    y: int


@dataclass(frozen=True)
class RelativeOffset:
    target: str
    dx: int
    dy: int
    source: str


@dataclass(frozen=True)
class Midpoint:
    target: str
    a: str
    b: str


Dependency = Union[AbsolutePos, RelativeOffset, Midpoint]

PATTERNS = [
    (re.compile(r"^(\S+) is at ([+-]?\d+),([+-]?\d+)$"), lambda m: AbsolutePos(m[1], int(m[2]), int(m[3]))),
    (re.compile(r"^(\S+) is ([+-]?\d+),([+-]?\d+) from (\S+)$"), lambda m: RelativeOffset(m[1], int(m[2]), int(m[3]), m[4])),
    (re.compile(r"^(\S+) is between (\S+) and (\S+)$"), lambda m: Midpoint(m[1], m[2], m[3])),
]


def parse_dependencies(text: str) -> list[Dependency]:
    deps: list[Dependency] = []
    for line in text.strip().splitlines():
        line = line.strip()
        if not line:
            continue
        for regex, builder in PATTERNS:
            if match := regex.match(line):
                deps.append(builder(match))
                break
        else:
            raise ValueError(f"Unrecognized line: {line}")
    return deps


if __name__ == "__main__":
    res = {}
    with open("input.txt", "r") as f:
        dependencies = parse_dependencies(f.read())
    for dep in dependencies:
        if type(dep) is AbsolutePos and dep.target not in res:
            res[dep.target] = (dep.x, dep.y)

    changed = True
    while changed:
        changed = False
        for dep in dependencies:
            if isinstance(dep, RelativeOffset):
                if dep.source in res and dep.target not in res:
                    sx, sy = res[dep.source]
                    res[dep.target] = (sx + dep.dx, sy + dep.dy)
                    changed = True
                elif dep.target in res and dep.source not in res:
                    tx, ty = res[dep.target]
                    res[dep.source] = (tx - dep.dx, ty - dep.dy)
                    changed = True

            elif isinstance(dep, Midpoint):
                if dep.a in res and dep.b in res and dep.target not in res:
                    ax, ay = res[dep.a]
                    bx, by = res[dep.b]
                    res[dep.target] = ((ax + bx) // 2, (ay + by) // 2)
                    changed = True
                elif dep.target in res and dep.a in res and dep.b not in res:
                    tx, ty = res[dep.target]
                    ax, ay = res[dep.a]
                    res[dep.b] = (2 * tx - ax, 2 * ty - ay)
                    changed = True
                elif dep.target in res and dep.b in res and dep.a not in res:
                    tx, ty = res[dep.target]
                    bx, by = res[dep.b]
                    res[dep.a] = (2 * tx - bx, 2 * ty - by)
                    changed = True


print(res)
            



