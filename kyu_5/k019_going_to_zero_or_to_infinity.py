"""
Going to zero or to infinity?

Consider the following numbers (where n! is factorial(n)):

u1 = (1 / 1!) * (1!)
u2 = (1 / 2!) * (1! + 2!)
u3 = (1 / 3!) * (1! + 2! + 3!)
...
un = (1 / n!) * (1! + 2! + 3! + ... + n!)
Which will win: 1 / n! or (1! + 2! + 3! + ... + n!)?

Are these numbers going to 0 because of 1/n! or to infinity due to the sum of factorials or to another number?

Task
Calculate (1 / n!) * (1! + 2! + 3! + ... + n!) for a given n, where n is an integer greater or equal to 1.

Your result should be within 10^-6 of the expected one.

Remark
Keep in mind that factorials grow rather rapidly, and you need to handle large inputs.

Hint
You could try to simplify the expression.
"""
import math


def going(n):
    u = 1.0
    for i in range(2, n + 1):
        u = 1.0 + u / i
    return u


assert math.isclose(going(5), 1.275, rel_tol=1e-6) is True
assert math.isclose(going(6), 1.2125, rel_tol=1e-6) is True
assert math.isclose(going(7), 1.173214, rel_tol=1e-6) is True
