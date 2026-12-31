# 69. Sqrt(x) — v2: Newton's method

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sqrtx/)

## Problem

Given a non-negative integer `x`, return the square root of `x` rounded **down** to an integer, without using built-in power or square
root functions.

**Example**
```
4 → 2,   8 → 2 (2.828…)
```

**Constraints**
* `0 <= x <= 2^31 - 1`

## Approach: Newton's method

> Newton's method: repeatedly average r with x / r; it converges quickly to the integer square root.

**Integer Newton iteration.** Start with `r = x` and repeat `r = (r + x / r) / 2` while `r * r > x` (using `long`). The sequence only
decreases and stops at the floor of √x.

* Time: **O(log x)** — Newton's method roughly doubles the number of correct digits per step.
* Space: **O(1)** — one long.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0069/v2/SqrtX.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0069/v2/SqrtXTest.java` | JUnit 6 tests |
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

* [v1-binary-search](../v1-binary-search/README.md): Binary search (`O(log x)` time, `O(1)` space)
