# 1312. Minimum Insertion Steps to Make a String Palindrome — v2: Interval DP in one row

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-insertion-steps-to-make-a-string-palindrome/)

## Problem

In one step, insert any character at any position. Return the fewest steps to make `s` a palindrome.

**Example**
```
"zzazz"    → 0
"mbadm"    → 2
"leetcode" → 5
```

**Constraints**
* `1 <= s.length <= 500`

## Approach: Interval DP in one row

> Equal ends need nothing; otherwise insert a partner for one of the two ends.

**Substrings.** `steps(i, j)` is the result for `s[i..j]`. If both ends are equal, it is `steps(i + 1, j - 1)`; otherwise `1 + min(steps(i + 1, j), steps(i, j - 1))`. Going through `i` from the end, one row and the old diagonal value are enough.

* Time: **O(n²)** — all substrings.
* Space: **O(n)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1312/v2/PalindromeInsertions.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1312/v2/PalindromeInsertionsTest.java` | JUnit 6 tests |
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

* [v1-longest-common-subsequence-with-the-reverse](../v1-longest-common-subsequence-with-the-reverse/README.md): Longest common subsequence with the reverse (`O(n²)` time, `O(n²)` space)
