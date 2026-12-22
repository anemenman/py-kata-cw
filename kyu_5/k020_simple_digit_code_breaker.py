"""
Simple digit code breaker

In this kata, you have to break a code of 3 digits. The tryCode() function is called in loop with a max of 10 attempts.
It have to return an array of 3 digits.

During the first call, the "indications" parameter is null, then it is the result array of the confrontation between
last proposition and solution. You may have 3 different values:

0 means the proposed digit is correct

1 means the proposed digit is lower than the correct one

-1 means the proposed digit is higher than the correct one

Pseudo-algorithm example :

solution is randomly created, in this example this [1,2,3]

tryCode(null) => [0, 2, 4] // for the first call, indications is null, we assume that it returns [0,2,4]

tryCode([1, 0, -1]) // [0, 2, 4] isn't the solution, so tryCode() is called again, with the indications [1, 0, -1]
as explained above : 0 below 1 => 1 ; 2 == 2 => 0 ; 4 above 3 => -1

...so on, until tryCode() returns the solution or it is called up to 10 times (to avoid a brute force)
"""


# --- Наше упрощённое решение ---
def tryCode(indications):
    if indications is None or not hasattr(tryCode, 'L'):
        tryCode.L, tryCode.H = [0, 0, 0], [9, 9, 9]

    if indications is not None:
        for i, val in enumerate(indications):
            if val == 1:
                tryCode.L[i] = tryCode.G[i] + 1
            elif val == -1:
                tryCode.H[i] = tryCode.G[i] - 1
            else:
                tryCode.L[i] = tryCode.H[i] = tryCode.G[i]

    tryCode.G = [(l + h) // 2 for l, h in zip(tryCode.L, tryCode.H)]
    return tryCode.G


def run_test(solution):
    print(f"\n🔐 Secret code test: {solution}")

    for attr in ['L', 'H', 'G']:
        if hasattr(tryCode, attr):
            delattr(tryCode, attr)

    indications = None

    for attempt in range(1, 11):
        guess = tryCode(indications)

        if guess == solution:
            print(f"✅ Attempt {attempt}: {guess} -> Success! The code has been cracked.")
            return True

        indications = []
        for g, s in zip(guess, solution):
            if g < s:
                indications.append(1)
            elif g > s:
                indications.append(-1)
            else:
                indications.append(0)

        print(f"⏳ Attempt {attempt}: {guess} -> hints: {indications}")

    print("❌ Failure: 10 attempts limit exceeded!")
    return False


if __name__ == "__main__":
    run_test([1, 2, 3])
    run_test([0, 0, 0])
    run_test([9, 9, 9])
    run_test([5, 0, 9])
    run_test([8, 1, 4])
