a = list(map(int, input().split()))
def solve(a, i, min, max ):
    if i == len(a):
        return {
            "min": min,
            "max": max
        }
    if a[i] < min:
        min = a[i]
    if a[i] > max:
        max = a[i]
    return solve(a, i + 1, min, max)
print(solve(a, 0, a[0], a[0]))
