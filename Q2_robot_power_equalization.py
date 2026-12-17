# Question 2: Robot Power Equalization
# The total of |power[i] - x| is smallest when x is the median.
import sys


def equalize(power):
    power = sorted(power)
    median = power[len(power) // 2]
    total = 0
    for p in power:
        total += abs(p - median)
    return total


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    power = [int(x) for x in data[1:1 + n]]
    print(equalize(power))


if __name__ == "__main__":
    main()
