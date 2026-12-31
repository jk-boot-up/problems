# 2484. Count Palindromic Subsequences — v1: Range DP by palindrome length

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-palindromic-subsequences/)

## Problem

Given a string of digits `s`, return the number of its palindromic subsequences of length 5, modulo `10^9 + 7`. Different positions count separately.

**Example**
```
"103301"      → 2
"0000000"     → 21
"9999900000"  → 2
```

**Constraints**
* `1 <= s.length <= 10^4`

## Approach: Range DP by palindrome length

> Count palindromes of length 1, 3 and 5 inside every range.

**Ends must match.** For a target length, `f(len, i, j)` counts palindromic subsequences of that length in `s[i..j]`. Leave out one end or the other, subtract what was counted twice, and if the ends are equal, add those of length `len - 2` in between.

* Time: **O(n²)** — with the fixed number of lengths; every range once for each.
* Space: **O(n²)** — the tables.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2484/v1/CountPalindromicSubsequences.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2484/v1/CountPalindromicSubsequencesTest.java` | JUnit 6 tests |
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

* [v2-pairs-before-and-after-the-middle](../v2-pairs-before-and-after-the-middle/README.md): Pairs before and after the middle (`O(100 · n)` time, `O(100)` space)
