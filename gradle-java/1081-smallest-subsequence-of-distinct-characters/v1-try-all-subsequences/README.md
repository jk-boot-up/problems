# 1081. Smallest Subsequence of Distinct Characters — v1: Try all subsequences

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-subsequence-of-distinct-characters/)

## Problem

Return the smallest subsequence of `s` (alphabetically) that contains every distinct character of `s` exactly once.

**Example**
```
"bcabc"    → "abc"
"cbacdcbc" → "acdb"
```

**Constraints**
* `1 <= s.length <= 1000`, lowercase letters

## Approach: Try all subsequences

> Build every subsequence without repeated letters and keep the smallest complete one.

**Take or skip.** At each position, skip the letter, or take it if it is not used yet. At the end compare the complete results.

* Time: **O(n · 2^n)** — two choices per position, and comparing results.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1081/v1/SmallestDistinctSubsequence.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1081/v1/SmallestDistinctSubsequenceTest.java` | JUnit 6 tests |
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

* [v2-greedy-stack](../v2-greedy-stack/README.md): Greedy stack (`O(n)` time, `O(1)` space)
