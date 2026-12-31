# 474. Ones and Zeroes — v2: Knapsack with two limits

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/ones-and-zeroes/)

## Problem

Return the size of the largest subset of the binary strings `strs` that has at most `m` zeros and `n` ones in total.

**Example**
```
["10","0001","111001","1","0"], m = 5, n = 3 → 4
["10","0","1"], m = 1, n = 1                 → 2
```

**Constraints**
* up to `600` strings with up to `100` characters, `1 <= m, n <= 100`

## Approach: Knapsack with two limits

> Each string is an item with two weights; go through the table backwards so that it is used only once.

**0/1 knapsack.** `best[i][j]` is the largest number of strings with at most `i` zeros and `j` ones. For a string with `z` zeros and `o` ones, compare with `best[i - z][j - o] + 1`. Going from large to small indices makes sure that the entries used do not contain this string yet.

* Time: **O(s · m · n)** — a pass over the table for each of the `s` strings.
* Space: **O(m · n)** — one table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0474/v2/OnesAndZeroes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0474/v2/OnesAndZeroesTest.java` | JUnit 6 tests |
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

* [v1-memoized-choice](../v1-memoized-choice/README.md): Memoized choice (`O(s · m · n)` time, `O(s · m · n)` space)
