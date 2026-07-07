from math import factorial

# a. (5 marks)

def next_permutation(xs):
    # Step 1: Find the first index i such that xs[i] < xs[i+1] (from right to left)
    i = len(xs) - 2
    while i >= 0 and xs[i] >= xs[i + 1]:
        i -= 1

    if i < 0:
        return None  # No next permutation exists (already the last one)

    # Step 2: Find the smallest element larger than xs[i] to the right of i
    j = len(xs) - 1
    while xs[j] <= xs[i]:
        j -= 1

    # Step 3: Swap xs[i] and xs[j]
    xs[i], xs[j] = xs[j], xs[i]

    # Step 4: Reverse the elements to the right of i
    xs = xs[:i + 1] + list(reversed(xs[i + 1:]))
    return xs

# b. (5 marks)

def nth_permutation(xs, n):
    xs = sorted(xs)  # Ensure the list is in sorted order
    result = []
    length = len(xs)

    for _ in range(length):
        fact = factorial(len(xs) - 1)
        index = n // fact
        result.append(xs.pop(index))
        n %= fact

    return result

if __name__ == '__main__':
    print("Part a:")
    print(next_permutation([3, 1, 2, 4]))  # [3, 1, 4, 2]
    print(next_permutation([4, 3, 2, 1]))  # None (already the last permutation)
    print(next_permutation([1, 2, 3]))     # [1, 3, 2]

    print("\nPart b:")
    print(nth_permutation([0, 1, 2], 3))     # [1, 2, 0]
    print(nth_permutation([1, 2, 3, 4], 12)) # [3, 1, 2, 4]
    print(nth_permutation([1, 2, 3], 5))     # [3, 2, 1]