# Question 5: Integer to Roman Numeral
# Greedy: repeatedly take the largest value from the table that still fits.
import sys

TABLE = [
    (1000, "M"), (900, "CM"), (500, "D"), (400, "CD"),
    (100, "C"), (90, "XC"), (50, "L"), (40, "XL"),
    (10, "X"), (9, "IX"), (5, "V"), (4, "IV"), (1, "I"),
]


def to_roman(num):
    result = ""
    for value, symbol in TABLE:
        while num >= value:
            result += symbol
            num -= value
    return result


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    for i in range(1, n + 1):
        print(to_roman(int(data[i])))


if __name__ == "__main__":
    main()
