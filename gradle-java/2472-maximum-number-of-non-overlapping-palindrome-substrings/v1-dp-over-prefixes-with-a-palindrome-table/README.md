# 2472. Maximum Number of Non-overlapping Palindrome Substrings — v1: DP over prefixes with a palindrome table

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-number-of-non-overlapping-palindrome-substrings/)

## Problem

Choose substrings of `s` that do not overlap, are palindromes, and have at least `k` letters. Return the largest possible number of them.

**Example**
```
"abaccdbbd", k = 3 → 2   ("aba", "dbbd")
"adbcda", k = 2    → 0
```

**Constraints**
* `1 <= k <= s.length <= 2000`

## Approach: DP over prefixes with a palindrome table

> Compute all palindromes, then the best number for every prefix.

**Table and prefix DP.** `pal[i][j]` is true if the outer letters match and the inside is a palindrome. `best[j]` is the best for the first `j` letters: `best[j - 1]`, or `best[i] + 1` for a palindrome `i..j - 1` that is long enough.

* Time: **O(n²)** — all substrings.
* Space: **O(n²)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2472/v1/NonOverlappingPalindromes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2472/v1/NonOverlappingPalindromesTest.java` | JUnit 6 tests |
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

* [v2-take-the-palindrome-that-ends-first](../v2-take-the-palindrome-that-ends-first/README.md): Take the palindrome that ends first (`O(n · k)` time, `O(1)` space)
