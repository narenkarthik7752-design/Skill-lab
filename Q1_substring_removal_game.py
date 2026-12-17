# Question 1: Substring Removal Game
# Alex (odd vowels) moves first. If the string has at least one vowel,
# Alex can always win; if it has no vowels, Alex cannot move and Chris wins.
import sys

VOWELS = set("aeiou")


def find_winner(s):
    for ch in s:
        if ch in VOWELS:
            return "Alex"
    return "Chris"


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    for i in range(1, n + 1):
        print(find_winner(data[i]))


if __name__ == "__main__":
    main()
