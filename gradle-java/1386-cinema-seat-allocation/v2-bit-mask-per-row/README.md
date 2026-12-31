# 1386. Cinema Seat Allocation — v2: Bit mask per row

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

## Approach: Bit mask per row

> Only rows with reservations need a look; three masks test the possible places for a group.

**Start with two groups per row.** Rows without reservations hold two groups. For the others, collect the reserved seats as bits. If 2–5 and 6–9 are free, two groups fit; if any of the three blocks is free, one; otherwise none.

* Time: **O(r)** — `r` reserved seats.
* Space: **O(r)** — a mask for each row that occurs.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1386/v2/CinemaSeats.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1386/v2/CinemaSeatsTest.java` | JUnit 6 tests |
| `animation/index.html` | Animated walkthrough with spoken narration |
| `HOW_TO_RUN.md`, `.html`, `.pdf` | How to run this project, step by step |

## Build and test

Step-by-step guide: [Markdown](HOW_TO_RUN.md), [HTML](HOW_TO_RUN.html) or [PDF](HOW_TO_RUN.pdf).

This folder is a standalone Gradle 9.8.2 project. Only a JDK is needed to start Gradle; JDK 25 is downloaded
automatically if it is missing.

```bash
./gradlew test
```

## Animation

Open [`animation/index.html`](animation/index.html) in a browser. It has three tabs:

* **Problem:** the statement and the key idea.
* **Walkthrough:** pick a scenario and press **Play**. Each step is animated and read aloud by your browser's speech
  engine (use the 🔊 *Narration* button to turn the voice on or off; Amy reads unless you choose another voice from the list). Keys: space = play/pause, ← / → = step, 1–9 = scenario.
* **Complexity:** time and space cost, plotted against the common growth curves, and compared with the other approaches.

Switch between Light, Medium and Dark themes in the header.

## Other approaches

* [v1-sort-the-reservations](../v1-sort-the-reservations/README.md): Sort the reservations (`O(r log r)` time, `O(r)` space)
