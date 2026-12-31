# 3432. Count Partitions with Even Sum Difference — v1: Add up both sides

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-partitions-with-even-sum-difference/)

## Problem

A partition index `i` (`0 <= i < n - 1`) splits `nums` into two non-empty parts. Return for how many of them the difference of both sums is even.

**Example**
```
[10,10,3,7,6] → 4
[1,2,2]       → 0
[2,4,6,8]     → 3
```

**Constraints**
* `2 <= n <= 100`

## Approach: Add up both sides

> Compute both sums for each partition.

**Brute force.** Add the left numbers and subtract the right ones.

* Time: **O(n²)** — `n - 1` partitions with `n` numbers.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3432/v1/EvenPartitions.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3432/v1/EvenPartitionsTest.java` | JUnit 6 tests |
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

* [v2-parity-of-the-total](../v2-parity-of-the-total/README.md): Parity of the total (`O(n)` time, `O(1)` space)
