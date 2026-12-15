"""
Consecutive k-Primes

A natural number is called k-prime if it has exactly k prime factors, counted with multiplicity. A natural number is
thus prime if and only if it is 1-prime.

Examples:
k = 2 -> 4, 6, 9, 10, 14, 15, 21, 22, …
k = 3 -> 8, 12, 18, 20, 27, 28, 30, …
k = 5 -> 32, 48, 72, 80, 108, 112, …
Task:
Given an integer k and a list arr of positive integers the function consec_kprimes (or its variants in other languages)
returns how many times in the sequence arr numbers come up twice in a row with exactly k prime factors?

Examples:
arr = [10005, 10030, 10026, 10008, 10016, 10028, 10004]
consec_kprimes(4, arr) => 3 because 10005 and 10030 are consecutive 4-primes, 10030 and 10026 too as well as 10028 and
10004 but 10008 and 10016 are 6-primes.

consec_kprimes(4, [10175, 10185, 10180, 10197]) => 3 because 10175-10185 and 10185- 10180 and 10180-10197 are all
consecutive 4-primes.

"""


def consec_kprimes(k, arr):
    def count_prime_factors(n):
        count = 0
        while n % 2 == 0:
            count += 1
            n //= 2
        d = 3
        while d * d <= n:
            while n % d == 0:
                count += 1
                n //= d
            d += 2
        return count + (1 if n > 1 else 0)

    counts = [count_prime_factors(x) for x in arr]
    return sum(a == k and b == k for a, b in zip(counts, counts[1:]))


assert consec_kprimes(2,
                      [10081, 10071, 10077, 10065, 10060, 10070, 10086, 10083, 10078, 10076, 10089, 10085, 10063, 10074,
                       10068, 10073, 10072, 10075]) == 2
assert consec_kprimes(6, [10064]) == 0
assert consec_kprimes(1, [10054, 10039, 10053, 10051, 10047, 10043, 10037, 10034]) == 0
assert consec_kprimes(3, [10158, 10182, 10184, 10172, 10179, 10168, 10156, 10165, 10155, 10161, 10178, 10170]) == 5
assert consec_kprimes(2,
                      [10110, 10102, 10097, 10113, 10123, 10109, 10118, 10119, 10117, 10115, 10101, 10121, 10122]) == 7

assert consec_kprimes(2, [10123, 10122, 10132, 10129, 10145, 10148, 10147, 10135, 10146, 10134]) == 2
assert consec_kprimes(3, [10184, 10182, 10194, 10191, 10190, 10204, 10188, 10186, 10210, 10199, 10203, 10196, 10205,
                          10209]) == 10
assert consec_kprimes(2,
                      [10060, 10068, 10070, 10057, 10065, 10052, 10046, 10042, 10049, 10063, 10041, 10045, 10055]) == 4
assert consec_kprimes(3, [10156, 10153, 10143, 10150, 10155, 10142, 10158, 10137, 10149, 10136, 10138, 10161]) == 6
assert consec_kprimes(4, [10140, 10122, 10132, 10134, 10120, 10115, 10128]) == 2

assert consec_kprimes(6, [10098]) == 0
assert consec_kprimes(3, [10130, 10131, 10138, 10149, 10127, 10124, 10150, 10143, 10126, 10136, 10137, 10142]) == 6
assert consec_kprimes(2, [10117, 10109, 10121, 10134, 10115, 10122, 10119, 10123, 10113, 10129, 10118, 10132, 10110,
                          10135]) == 6
assert consec_kprimes(6, [10176, 10164]) == 0
assert consec_kprimes(1, [10182, 10191, 10163, 10172, 10178, 10190, 10177, 10186, 10169, 10161, 10165, 10181]) == 0

assert consec_kprimes(5, [10116, 10108, 10092, 10104, 10100, 10096, 10088]) == 6
assert consec_kprimes(5, [10188, 10192, 10212, 10184, 10200, 10208]) == 1
assert consec_kprimes(4, [10175, 10185, 10180, 10197]) == 3
assert consec_kprimes(1, [10091, 10090, 10082, 10103, 10095, 10106, 10107, 10084, 10105, 10093, 10087, 10099]) == 0
assert consec_kprimes(1, [10054, 10061, 10059, 10058, 10067, 10066, 10053, 10079, 10069, 10082]) == 1
