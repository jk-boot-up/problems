# 1781. Sum of Beauty of All Substrings — v2: Extend each substring

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-beauty-of-all-substrings/)

## Problem

The beauty of a string is the count of its most frequent letter minus the count of its least frequent letter that occurs. Return the sum of the beauty of all substrings of `s`.

**Example**
```
"aabcb"   → 5
"aabcbaa" → 17
```

**Constraints**
* `1 <= s.length <= 500`, lowercase letters

## Approach: Extend each substring

> Fix the start, add one letter at a time and keep 26 counters.

**Reuse the counters.** Two substrings with the same start differ by one letter only, so one counter changes per step. Afterwards, look at the 26 counters for the largest and the smallest positive one.

* Time: **O(26 · n²)** — a constant amount of work for each substring.
* Space: **O(1)** — 26 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1781/v2/SubstringBeauty.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1781/v2/SubstringBeautyTest.java` | JUnit 6 tests |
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

* [v1-count-every-substring-again](../v1-count-every-substring-again/README.md): Count every substring again (`O(n³)` time, `O(1)` space)
