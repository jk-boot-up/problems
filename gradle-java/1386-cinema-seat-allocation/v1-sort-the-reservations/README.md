# 1386. Cinema Seat Allocation — v1: Sort the reservations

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

## Approach: Sort the reservations

> Sort by row, then test the three blocks for each run of equal rows.

**Groups of equal rows.** After sorting, the reservations of a row are neighbours. For each run, note which blocks are hit, seat by seat, and add the difference to two groups per row.

* Time: **O(r log r)** — sorting `r` reservations.
* Space: **O(r)** — the sorted copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1386/v1/CinemaSeats.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1386/v1/CinemaSeatsTest.java` | JUnit 6 tests |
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

* [v2-bit-mask-per-row](../v2-bit-mask-per-row/README.md): Bit mask per row (`O(r)` time, `O(r)` space)
