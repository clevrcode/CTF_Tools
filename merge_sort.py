#/////////////////////////////////////////////////////////////////////////////////////////////////
# Merge sorting algorithm
#/////////////////////////////////////////////////////////////////////////////////////////////////

import sys

SENTINEL = sys.maxsize

def merge(pa, p, q, r):
    """ Merge array

    Args:
        pa (array): array to be merged
        p (int): first index
        q (int): middle index
        r (int): last index

    Returns:
        array: merged array
    """
    n1 = q - p + 1
    n2 = r - q

    # print(f">>>merge(A, {p}, {q}, {r})")

    L = []
    R = []
    P = pa # [ x for x in range(len(pa)) ]

    for i in range(n1):
        L.append(pa[p + i])
    for j in range(n2):
        R.append(pa[q + j + 1])

    L.append(SENTINEL)
    R.append(SENTINEL)

    i = 0
    j = 0   
    for k in range(p, r+1):
    
        if L[i] <= R[j]:
            P[k] = L[i]
            i = i + 1
        else:
            P[k] = R[j]
            j = j + 1

    # print(f"<<<merge(A, {p}, {q}, {r})")
    # for i in range(p, r+1):
    #     print(f"A[{i}] = {P[i]}")
    return P

def merge_sort(pa, p=0, r=-1):
    """ Merge sort algorithm

    Args:
        pa (array): array to sort
        p (int): first index (default to 0)
        r (int): last index (default to last index)
    """
    # print(f">>merge_sort(A, {p}, {r})")
    if r == -1:
        r = len(pa)-1

    if (p < r):
        q = int((p + r) / 2)
        merge_sort(pa, p, q)
        merge_sort(pa, q + 1, r)
        pa = merge(pa, p, q, r)
    # print(f"<<merge_sort(A, {p}, {r})")


if __name__ == "__main__":
    
    import random
    random.seed()

    p = []
    for i in range(50):
        p.append(random.randint(0, 100))

    print(p)
    print(f"Starting with merge_sort(p, 0, {len(p)-1}) ...")
    merge_sort(p)
    print("merge_sort() complete")
    print(p)
    
    # last = 0
    for x in range(1, len(p)):
        assert(p[x] >= p[x-1])
        # last = x
    