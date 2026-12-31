# 2571. Minimum Operations to Reduce an Integer to 0 — v1: Try both operations

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-operations-to-reduce-an-integer-to-0/)

## Problem

In one operation, add or subtract a power of 2. Return the fewest operations that turn `n` into 0.

**Example**
```
39 → 3   (39 + 1 = 40, − 8 = 32, − 32 = 0)
54 → 3
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Try both operations

> Remove trailing zeros; for an odd number, try adding and subtracting 1.

**Recursion.** Halving costs nothing, because the powers can be shifted too. An odd number needs an operation with 1, in one of the two directions. Both results are even and roughly half as large.

* Time: **O(n)** — two branches on each of up to log n levels.
* Space: **O(log n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2571/v1/ReduceIntegerToZero.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2571/v1/ReduceIntegerToZeroTest.java` | JUnit 6 tests |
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

* [v2-greedy-on-the-last-two-bits](../v2-greedy-on-the-last-two-bits/README.md): Greedy on the last two bits (`O(log n)` time, `O(1)` space)
* [v3-bits-of-n-xor-3n](../v3-bits-of-n-xor-3n/README.md): Bits of n xor 3n (`O(1)` time, `O(1)` space)
