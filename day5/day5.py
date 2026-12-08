from functools import partial
from itertools import product

# Enable 4 digit clamping - basically, False solves part 1 while True solves part 2
CLAMP = True
BUTTON_PRESSES = 3 if not CLAMP else 30


def _within_limit(val: int) -> bool:
    if not CLAMP:
        return True
    return len(str(abs(val))) <= 4


def div(input: int, parameter: int = 3) -> int:
    res = input // parameter
    return res if _within_limit(res) else input


def replace(input: int, source: int, target: int = 9) -> int:
    res = int(str(input).replace(str(source), str(target)))
    return res if _within_limit(res) else input


def mult(input: int, parameter: int) -> int:
    res = input * parameter
    return res if _within_limit(res) else input


def oct(input: int) -> int:
    res = int(f"{input:o}")
    return res if _within_limit(res) else input


def append(input: int, val: int) -> int:
    if CLAMP and len(str(abs(input))) >= 4:
        return input
    return val if input == 0 else int(str(input) + str(val))


def backspace(input: int) -> int:
    s = str(input)[:-1]
    return int(s) if s and s != "-" else 0


def test_basic():
    assert div(3) == 1
    assert div(4) == div(3)
    assert div(5) == div(4) == 1
    assert replace(1234, 4) == 1239
    assert replace(4234, 4) == 9239
    assert mult(1, 10) == mult(2, 5)
    assert oct(oct(123)) == 255
    assert backspace(123) == 12
    assert backspace(1) == 0
    assert backspace(0) == 0


funcs = [
    partial(div, parameter=3),
    partial(replace, source=1, target=9),
    partial(oct),
    partial(mult, parameter=5),
    partial(append, val=2),
    partial(replace, source=0, target=9),
    partial(append, val=3),
    partial(backspace),
    partial(mult, parameter=9),
]

# Actual logic
seen_vals = {0}
for i in range(0, BUTTON_PRESSES):
     newly_seen_values = set()
     for func in funcs:
         for val in seen_vals:
            newly_seen_values.add(func(val))

     if seen_vals == newly_seen_values:
        break
     seen_vals = seen_vals | newly_seen_values


print(sum(seen_vals))


# test given in problem statement to debug
# [9] [*9] [/2] [1->9] [oct] [bksp]


funcs = [
    partial(div, parameter=2),
    partial(replace, source=1, target=9),
    partial(oct),
    partial(mult, parameter=9),
    partial(append, val=9),
    partial(backspace),
]

# Actual logic
test_seen_vals = set()
test_perms = list(product(funcs, repeat=3))


# Actual logic
seen_vals = {0}
for i in range(0, BUTTON_PRESSES):
     newly_seen_values = set()
     for func in funcs:
         for val in seen_vals:
            newly_seen_values.add(func(val))
     if seen_vals == newly_seen_values:
         break
         
     seen_vals = seen_vals | newly_seen_values


print(sum(seen_vals))
