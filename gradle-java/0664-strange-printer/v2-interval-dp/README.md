# 664. Strange Printer — v2: Interval DP

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/strange-printer/)

## Problem

A printer can print a run of one character per turn, anywhere, over what is already there. Return the minimum number of turns to print `s`.

**Example**
```
"aaabbb" → 2
"aba"    → 2
```

**Constraints**
* `1 <= s.length <= 100`

## Approach: Interval DP

> Print the first letter together with a later equal letter, and it costs nothing extra.

**Share a turn.** `dp[i][j]` is the fewest turns for `s[i..j]`. Printing `s[i]` on its own costs `1 + dp[i+1][j]`. If `s[k] == s[i]`, the turn that prints `s[k]` can start at `i`, so the cost is `dp[i][k-1] + dp[k+1][j]`: position `k` comes for free with the turn of `i`.

* Time: **O(n³)** — all intervals and split points.
* Space: **O(n²)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0664/v2/StrangePrinter.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0664/v2/StrangePrinterTest.java` | JUnit 6 tests |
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

* [v1-recursion-without-a-table](../v1-recursion-without-a-table/README.md): Recursion without a table (`O(3^n)` time, `O(n)` space)
