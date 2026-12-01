from collections import Counter
from functools import reduce
import operator


### Most common
values = []
with open("input.txt", "r") as input:
    for line in input:
        values.append(int(line))

cnt = Counter(values)

vals = [a[0] for a in cnt.most_common()]
print("Most common:")
print(reduce(operator.mul, vals[0:3], 1))


### Least common

print("Least common:")
print(reduce(operator.mul, vals[-1:-4:-1], 1))
