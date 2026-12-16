#  recursive function to generate permutations
#  - generate all perms of elements from v[]
#    ex: to print all permutations of 3 elements of vector v[] = { 1, 2, 3, 4, 5 }
#    call permutations(v, 0, 3);

def permutations(v, i, k):
    # /* this function generates the permutations of the array
    #  * from element i to element n-1
    #  */

    # /* if we are at the end of the array, we have one permutation
    #  * we can use (here we print it; you could as easily hand the
    #  * array off to some other function that uses it for something
    #  */
    # count = 0
    n = len(v)
    if i == k:
        yield v[:k]
    else:
        # /* recursively explore the permutations starting
        #  * at index i going through index n-1
        #  */
        for j in range(i, n):
            # /* try the array with i and j switched */
            v[i], v[j] = v[j], v[i]
            yield from permutations(v, i+1, k)
            # /* swap them back the way they were */
            v[i], v[j] = v[j], v[i]


# /* This program accepts n and k on the command line, then prints
#  * all n C k combinations of integers from 1..n
#  */

def combinations(n, k):
    count = 0
    r = 1 << n

    # i goes through all n-bit numbers
    for i in range(r):
        # /* masking the j'th bit as j goes through all the bits,
        #  * count the number of 1 bits.  this is called finding
        #  * a population count.
        #  */
        c = 0
        for j in range(32):
            if i & (1 << j):
                c += 1

        # /* if that number is equal to k, print the combination... */
        if c == k:
            sol = [j+1 for j in range(32) if (i & (1 << j)) != 0]
            yield sol
            count += 1
    return count


if __name__ == '__main__':

    import string
    # v = [1, 2, 3, 4, 5, 6]
    # n!/(n-k)!  26!/(26-4)! = 358,800
    # v = list(string.ascii_uppercase)
    # print("Permutations:")
    # count = 0
    # for prm in permutations(v, 0, 3):
    #     print(prm)
    #     count += 1
    # print(count)

    # ---------------
    # n!/k!(n-k)!  for 4 out of 10 = 210
    # print("Combinations: 4 out of 10")
    count = 0
    for cmb in combinations(10, 4):
        print(cmb)
        count += 1
    print(count)
