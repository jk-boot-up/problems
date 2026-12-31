# 413. Arithmetic Slices — v1: Extend from every start

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/arithmetic-slices/)

## Problem

An array is **arithmetic** if it has at least three elements and equal differences between neighbours. Return the number of arithmetic
contiguous subarrays of `nums`.

**Example**
```
[1,2,3,4] → 3   ([1,2,3], [2,3,4], [1,2,3,4])
[1]       → 0
```

**Constraints**
* `1 <= nums.length <= 5000`

## Approach: Extend from every start

> Lengthen each slice as long as the difference stays the same.

**Brute force with early end.** Every extension beyond two numbers is one more slice. The first different step ends the search, since all longer slices contain it.

* Time: **O(n²)** — for one long run.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0413/v1/ArithmeticSlices.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0413/v1/ArithmeticSlicesTest.java` | JUnit 6 tests |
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

* [v2-run-length-dp](../v2-run-length-dp/README.md): Run length DP (`O(n)` time, `O(1)` space)
