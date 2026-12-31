# 2472. Maximum Number of Non-overlapping Palindrome Substrings — v2: Take the palindrome that ends first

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

## Approach: Take the palindrome that ends first

> Only lengths k and k + 1 matter; whenever one ends here behind the last choice, take it.

**Short ones are enough.** Removing both outer letters of a palindrome leaves a palindrome, so each long one contains one of length `k` or `k + 1`. As with intervals, always take the one that ends earliest: for each end, test these two lengths, starting behind the last chosen one.

* Time: **O(n · k)** — two checks of up to `k` letters per position.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2472/v2/NonOverlappingPalindromes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2472/v2/NonOverlappingPalindromesTest.java` | JUnit 6 tests |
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

* [v1-dp-over-prefixes-with-a-palindrome-table](../v1-dp-over-prefixes-with-a-palindrome-table/README.md): DP over prefixes with a palindrome table (`O(n²)` time, `O(n²)` space)
