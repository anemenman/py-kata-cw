"""
k-Primes

A natural number is called k-prime if it has exactly k prime factors, counted with multiplicity. For example:

k = 2  -->  4, 6, 9, 10, 14, 15, 21, 22, ...
k = 3  -->  8, 12, 18, 20, 27, 28, 30, ...
k = 5  -->  32, 48, 72, 80, 108, 112, ...
A natural number is thus prime if and only if it is 1-prime.

Task:
Complete the function count_Kprimes (or countKprimes, count-K-primes, kPrimes) which is given parameters k, start, end
(or nd) and returns an array (or a list or a string depending on the language - see "Solution" and "Sample Tests") of
the k-primes between start (inclusive) and end (inclusive).

Example:
countKprimes(5, 500, 600) --> [500, 520, 552, 567, 588, 592, 594]
Notes:

The first function would have been better named: findKprimes or kPrimes :-)
In C some helper functions are given (see declarations in 'Solution').
For Go: nil slice is expected when there are no k-primes between start and end.
Second Task: puzzle (not for Shell)
Given a positive integer s, find the total number of solutions of the equation a + b + c = s, where a is 1-prime, b is
3-prime, and c is 7-prime.

Call this function puzzle(s).

Examples:
puzzle(138)  -->  1  because [2 + 8 + 128] is the only solution
puzzle(143)  -->  2  because [3 + 12 + 128] and [7 + 8 + 128] are the solutions
"""
import numpy as np

_sieve_cache = {}
_MAX_CACHED = 0


def _ensure_sieve(n):
    global _MAX_CACHED
    if n <= _MAX_CACHED:
        return _sieve_cache[_MAX_CACHED]

    factors = np.zeros(n + 1, dtype=np.int8)
    for i in range(2, n + 1):
        if factors[i] == 0:
            step = i
            while step <= n:
                factors[step:n + 1:step] += 1
                step *= i

    _sieve_cache[n] = factors
    _MAX_CACHED = max(_MAX_CACHED, n)
    return factors


def count_Kprimes(k, start, end):
    if k == 0:
        return [1] if start <= 1 <= end else []
    if end < 2:
        return []

    factors = _ensure_sieve(end)
    mask = (factors[start:end + 1] == k)
    return (np.nonzero(mask)[0] + start).tolist()


def puzzle(s):
    if s < 138:
        return 0

    factors = _ensure_sieve(s)

    a_end = min(s - 135, s + 1)
    b_end = min(s - 129, s + 1)
    c_end = min(s - 9, s + 1)

    if a_end <= 2 or b_end <= 8 or c_end <= 128:
        return 0

    primes_1 = np.nonzero(factors[2:a_end] == 1)[0] + 2
    primes_3 = np.nonzero(factors[8:b_end] == 3)[0] + 8
    primes_7 = np.nonzero(factors[128:c_end] == 7)[0] + 128

    if len(primes_1) == 0 or len(primes_3) == 0 or len(primes_7) == 0:
        return 0

    is_3 = np.zeros(s + 1, dtype=bool)
    is_3[primes_3] = True

    count = 0
    for c in primes_7:
        target = s - int(c)
        if target < 10:
            break

        idx = np.searchsorted(primes_1, target - 7)

        if idx == 0:
            continue

        a_vals = primes_1[:idx]
        count += int(np.sum(is_3[target - a_vals]))

    return count


assert count_Kprimes(2, 0, 100) == [4, 6, 9, 10, 14, 15, 21, 22, 25, 26, 33, 34, 35, 38, 39, 46, 49, 51, 55, 57, 58, 62,
                                    65, 69, 74, 77, 82, 85, 86, 87, 91, 93, 94, 95]
assert count_Kprimes(3, 0, 100) == [8, 12, 18, 20, 27, 28, 30, 42, 44, 45, 50, 52, 63, 66, 68, 70, 75, 76, 78, 92, 98,
                                    99]
assert count_Kprimes(5, 1000, 1100) == [1020, 1026, 1032, 1044, 1050, 1053, 1064, 1072, 1092, 1100]
assert count_Kprimes(5, 500, 600) == [500, 520, 552, 567, 588, 592, 594]
