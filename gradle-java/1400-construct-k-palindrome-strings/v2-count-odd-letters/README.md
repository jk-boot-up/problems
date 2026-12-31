# 1400. Construct K Palindrome Strings — v2: Count odd letters

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/construct-k-palindrome-strings/)

## Problem

Return whether all characters of `s` can be used to build exactly `k` non-empty palindromes.

**Example**
```
"annabelle", k = 2 → true    ("anna", "elble")
"leetcode", k = 3  → false
"true", k = 4      → true
```

**Constraints**
* `1 <= s.length, k <= 10^5`

## Approach: Count odd letters

> Every palindrome can hold at most one letter with an odd count.

**Lower and upper limit.** Each letter with an odd count needs its own palindrome with this letter in the middle, so at least `odd` palindromes are necessary. At most `s.length()` are possible. Every number between works: single letters can be split off, and pairs can be added anywhere. A bitmask holds the parity of all letters.

* Time: **O(n)** — one pass.
* Space: **O(1)** — one integer.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1400/v2/KPalindromeStrings.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1400/v2/KPalindromeStringsTest.java` | JUnit 6 tests |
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

* [v1-sort-the-letters](../v1-sort-the-letters/README.md): Sort the letters (`O(n log n)` time, `O(n)` space)
