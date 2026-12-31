# 1400. Construct K Palindrome Strings — v1: Sort the letters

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

## Approach: Sort the letters

> After sorting, equal letters stand together and their counts can be read off.

**Runs.** Every run of odd length needs its own palindrome.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the sorted letters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1400/v1/KPalindromeStrings.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1400/v1/KPalindromeStringsTest.java` | JUnit 6 tests |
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

* [v2-count-odd-letters](../v2-count-odd-letters/README.md): Count odd letters (`O(n)` time, `O(1)` space)
