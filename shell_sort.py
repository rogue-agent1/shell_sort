#!/usr/bin/env python3
"""Shell sort — diminishing increment sort."""
import sys, random
def shell_sort(arr):
    n = len(arr); gap = n // 2; comps = 0
    while gap > 0:
        for i in range(gap, n):
            temp = arr[i]; j = i
            while j >= gap and arr[j-gap] > temp:
                arr[j] = arr[j-gap]; j -= gap; comps += 1
            arr[j] = temp
        gap //= 2
    return comps
if __name__ == "__main__":
    n = int(sys.argv[1]) if len(sys.argv) > 1 else 30
    arr = random.sample(range(n*10), n)
    print(f"Input:  {arr[:15]}")
    c = shell_sort(arr)
    print(f"Sorted: {arr[:15]}")
    print(f"N={n}, comparisons={c}")
