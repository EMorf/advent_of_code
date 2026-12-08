seed = "rvjqnghc"

start = 1239 
ll = 8 * 2

N = 1
while len(seed) <= start + ll:
    index = N - 1
    substring = seed[index : index + N]
    print(index, index + N)
    print(substring)
    seed = seed + substring[::-1]

    N = N + 1

print(seed[start - 1:start - 1+ll])