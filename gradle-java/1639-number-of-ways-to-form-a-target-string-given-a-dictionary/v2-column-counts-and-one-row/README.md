# 1639. Number of Ways to Form a Target String Given a Dictionary — v2: Column counts and one row

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-ways-to-form-a-target-string-given-a-dictionary/)

## Problem

All `words` have the same length. Build `target` from left to right: each letter is taken from some word at column `k`, and afterwards only columns right of `k` may be used in any word. Return the number of ways modulo `10^9 + 7`.

**Example**
```
["acca","bbbb","caca"], "aba" → 6
["abba","baab"], "bab"        → 4
```

**Constraints**
* up to `1000` words of up to `1000` letters

## Approach: Column counts and one row

> Only how often a letter occurs in each column matters; use or skip every column once.

**Go through the columns.** `ways[j]` counts the ways to build the first `j` letters with the columns seen so far. A new column may be skipped, or provide letter `j` in as many ways as this letter occurs in it: `ways[j] += ways[j - 1] · count`. Go from high `j` to low, so each column is used at most once.

* Time: **O(W · L + L · T)** — counting letters in `W` words of length `L`, then the table for a target of length `T`.
* Space: **O(T)** — one row, and 26 counters per column.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1639/v2/WaysToFormTarget.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1639/v2/WaysToFormTargetTest.java` | JUnit 6 tests |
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

* [v1-memoized-recursion](../v1-memoized-recursion/README.md): Memoized recursion (`O(W · L + L · T)` time, `O(L · T)` space)
