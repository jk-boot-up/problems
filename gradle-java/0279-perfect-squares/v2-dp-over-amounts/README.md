# 279. Perfect Squares — v2: DP over amounts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/perfect-squares/)

## Problem

Return the least number of perfect squares (`1, 4, 9, 16, …`) that sum to `n`.

**Example**
```
12 → 3 (4 + 4 + 4),   13 → 2 (4 + 9)
```

**Constraints**
* `1 <= n <= 10^4`

## Approach: DP over amounts

> dp[n] = 1 + min over squares s ≤ n of dp[n − s]: the last square used, plus the best way to make the rest.

**Coin change with square coins.** `dp[0] = 0`; for each `i`, try every square `j² <= i`: `dp[i] = min(dp[i], dp[i - j²] + 1)`.

* Time: **O(n·√n)** — √n squares for each amount.
* Space: **O(n)** — the dp array.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0279/v2/PerfectSquares.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0279/v2/PerfectSquaresTest.java` | JUnit 6 tests |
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

* [v1-recursion](../v1-recursion/README.md): Recursion (`O(√nⁿ)` time, `O(n)` space)
* [v3-theorem-of-lagrange](../v3-theorem-of-lagrange/README.md): Theorem of Lagrange (`O(√n)` time, `O(1)` space)
