# 2384. Largest Palindromic Number — v1: Sort the digits

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-palindromic-number/)

## Problem

Form the largest possible palindrome from some digits of `num`, without a leading zero.

**Example**
```
"444947137" → "7449447"
"00009"     → "9"
```

**Constraints**
* `1 <= num.length <= 10^5`

## Approach: Sort the digits

> In descending order, equal digits are neighbours and form the pairs.

**Two neighbours at a time.** Go through the sorted digits. If two neighbours are equal, use them as a pair and move on by two; otherwise the first one is left over, and the first digit left over is the largest candidate for the middle. Pairs of zeros are skipped if nothing stands before them.

* Time: **O(n log n)** — sorting; then one pass.
* Space: **O(n)** — the digits and the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2384/v1/LargestPalindrome.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2384/v1/LargestPalindromeTest.java` | JUnit 6 tests |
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

* [v2-pairs-outside-largest-digit-in-the-middle](../v2-pairs-outside-largest-digit-in-the-middle/README.md): Pairs outside, largest digit in the middle (`O(n)` time, `O(n)` space)
