"""Report a few number-theory facts about a number given on the command line."""

import math
import sys


def is_prime(n):
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    for divisor in range(3, math.isqrt(n) + 1, 2):
        if n % divisor == 0:
            return False
    return True


def is_perfect_square(n):
    if n < 0:
        return False
    root = math.isqrt(n)
    return root * root == n


def is_fibonacci(n):
    # n is Fibonacci iff 5n^2 + 4 or 5n^2 - 4 is a perfect square.
    if n < 0:
        return False
    return is_perfect_square(5 * n * n + 4) or is_perfect_square(5 * n * n - 4)


def main():
    if len(sys.argv) < 2:
        print("Error: no number given.")
        print(f"Usage: python3 {sys.argv[0]} <number>")
        print(f"Example: python3 {sys.argv[0]} 144")
        return 1

    try:
        number = int(sys.argv[1])
    except ValueError:
        print(f"Error: '{sys.argv[1]}' is not a whole number.")
        return 1

    print(f"Facts about {number}:")
    print(f"  Prime          : {'yes' if is_prime(number) else 'no'}")
    print(f"  Perfect square : {'yes' if is_perfect_square(number) else 'no'}")
    print(f"  Fibonacci      : {'yes' if is_fibonacci(number) else 'no'}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
