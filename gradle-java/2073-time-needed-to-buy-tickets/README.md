# 2073. Time Needed to Buy Tickets

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Queue &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/time-needed-to-buy-tickets/)

## Problem

In each second, the person at the front buys one ticket and goes to the end of the line, or leaves if no more are needed. Return the time until person `k` has bought all tickets.

**Example**
```
tickets = [2,3,2], k = 2   → 6
tickets = [5,1,1,1], k = 0 → 8
```

**Constraints**
* `1 <= n, tickets[i] <= 100`

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-simulate-the-queue](v1-simulate-the-queue/README.md) | Simulate the queue | `O(n · t)` | `O(n)` | [▶ animation](v1-simulate-the-queue/animation/index.html) |
| [v2-count-what-each-person-buys](v2-count-what-each-person-buys/README.md) | Count what each person buys | `O(n)` | `O(1)` | [▶ animation](v2-count-what-each-person-buys/animation/index.html) |
