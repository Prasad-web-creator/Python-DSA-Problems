def fact(num):
    result = 1
    for i in range(1, num + 1):
        result *= i
    return result


def series(n, terms=5):
    total = fact(n) / fact(n + 1)

    for k in range(1, terms):
        # positive term
        total += fact(n - k) / fact(n + 2*k + 1)
        # negative term
        total -= k / fact(n + 2*k + 2)

    print(total)


series(2)
