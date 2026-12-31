# 367. Valid Perfect Square — v1: Subtract odd numbers

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-perfect-square/)

## Problem

Return `true` if `num` is a perfect square, without using a built-in square root.

**Example**
```
16 → true
14 → false
```

**Constraints**
* `1 <= num <= 2^31 - 1`

## Approach: Subtract odd numbers

> Squares are sums of consecutive odd numbers: 1, 1 + 3, 1 + 3 + 5, …

**Growing steps.** The difference between `r²` and `(r+1)²` is `2r + 1`. Subtract 1, 3, 5, … until nothing or less than nothing is left. No multiplication is needed, so nothing overflows.

* Time: **O(√n)** — one step per square; the chart shows the next larger class.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0367/v1/ValidPerfectSquare.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0367/v1/ValidPerfectSquareTest.java` | JUnit 6 tests |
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

* [v2-binary-search-on-the-root](../v2-binary-search-on-the-root/README.md): Binary search on the root (`O(log n)` time, `O(1)` space)
