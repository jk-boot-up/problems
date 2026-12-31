# 2484. Count Palindromic Subsequences — v2: Pairs before and after the middle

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

## Approach: Pairs before and after the middle

> A palindrome of length 5 is a pair, any middle digit, and the same pair mirrored; count the pairs on both sides.

**Fix the middle.** `before[a][b]` counts subsequences `a, b` left of the middle, and `after[b][a]` counts `b, a` right of it. The palindrome `a b x b a` with this middle contributes `before[a][b] * after[b][a]`. Moving the middle by one character
updates both tables with ten steps each.

* Time: **O(100 · n)** — 100 pairs per position.
* Space: **O(100)** — two 10 × 10 tables.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2484/v2/CountPalindromicSubsequences.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2484/v2/CountPalindromicSubsequencesTest.java` | JUnit 6 tests |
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

* [v1-range-dp-by-palindrome-length](../v1-range-dp-by-palindrome-length/README.md): Range DP by palindrome length (`O(n²)` time, `O(n²)` space)
