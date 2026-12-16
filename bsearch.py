# To use bisect.bisect_right first import bisect
# or use this version of binary search:

NOT_FOUND = -1 # redefine if needed

def bsearch(L, value):
    lo, hi = 0, len(L)-1
    while lo <= hi:
        mid = (lo + hi) // 2 # x//2 computes floor(x/2)
        if L[mid] < value:
            lo = mid + 1
        elif value < L[mid]:
            hi = mid - 1
        else:
            return mid
    return NOT_FOUND

def bsearchTest(n=11):
    L = range(n)
    for elt in L:
        assert bsearch(L, elt) == elt
    assert bsearch(L, n) == NOT_FOUND
    return "bsearchTest passed!"

if __name__ == "__main__":
    
    print(bsearchTest())
