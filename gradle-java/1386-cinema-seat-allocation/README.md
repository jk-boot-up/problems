# 1386. Cinema Seat Allocation

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/cinema-seat-allocation/)

## Problem

Each of `n` rows has seats 1 to 10 with aisles after seats 3 and 7. A group of four needs seats 2–5, 6–9 or 4–7 of one row. Return how many groups fit at most, given the reserved seats `[row, seat]`.

**Example**
```
n = 3, [[1,2],[1,3],[1,8],[2,6],[3,1],[3,10]] → 4
n = 2, [[2,1],[1,8],[2,6]]                    → 2
```

**Constraints**
* `1 <= n <= 10^9`, up to `10^4` reserved seats

## Solutions

Each folder below is a separate, self-contained Gradle project, ordered from the simplest idea to the most efficient one.
Open any of them on its own: it has its own Gradle wrapper, build files, README, tests and animation, and a
step-by-step guide on how to run it (`HOW_TO_RUN.md`, `.html` and `.pdf`).

| Project | Approach | Time | Space | Animation |
|---------|----------|------|-------|-----------|
| [v1-sort-the-reservations](v1-sort-the-reservations/README.md) | Sort the reservations | `O(r log r)` | `O(r)` | [▶ animation](v1-sort-the-reservations/animation/index.html) |
| [v2-bit-mask-per-row](v2-bit-mask-per-row/README.md) | Bit mask per row | `O(r)` | `O(r)` | [▶ animation](v2-bit-mask-per-row/animation/index.html) |
