# Question 4: Infected Chat Threads (findTime)
# Every infected thread removes one thread on its left each second until it
# is removed itself. Let T be the time the latest infected thread needs to
# clear everything on its left. For the first infected thread at index j,
# T = j. For the next infected thread at index j, with the previous one at
# index p, it first clears the gap (j - p - 1 threads) and removes thread p
# at second (j - p), then carries on from there, so T = max(T, j - p).
import sys


def find_time(conversation, infected):
    time_needed = 0
    prev = -1
    for j, ch in enumerate(conversation):
        if ch == infected:
            if prev == -1:
                time_needed = j
            else:
                time_needed = max(time_needed, j - prev)
            prev = j
    return time_needed


def main():
    data = sys.stdin.read().split()
    conversation = data[0]
    infected = data[1]
    print(find_time(conversation, infected))


if __name__ == "__main__":
    main()
