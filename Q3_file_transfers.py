# Question 3: Non-Overlapping File Transfers
# Sort by start time. Keep a min-heap of the end times of each schedule.
# A transfer [a, b] can reuse the schedule that ends earliest (end e)
# only if a > e + 1 (back-to-back intervals count as overlapping).
import sys
import heapq


def min_schedules(intervals):
    intervals.sort()
    ends = []  # min-heap: end time of the last transfer in each schedule
    for start, end in intervals:
        if ends and ends[0] + 1 < start:
            heapq.heapreplace(ends, end)  # reuse that schedule
        else:
            heapq.heappush(ends, end)     # open a new schedule
    return len(ends)


def main():
    data = sys.stdin.read().split()
    n = int(data[0])
    m = int(data[1])  # always 2
    intervals = []
    idx = 2
    for _ in range(n):
        intervals.append([int(data[idx]), int(data[idx + 1])])
        idx += m
    print(min_schedules(intervals))


if __name__ == "__main__":
    main()
