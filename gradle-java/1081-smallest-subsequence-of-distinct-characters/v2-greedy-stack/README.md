# 1081. Smallest Subsequence of Distinct Characters — v2: Greedy stack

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

## Approach: Greedy stack

> Keep the result rising; a larger letter may leave only if another copy of it is still to come.

**Count what is left.** Go through `s` with the number of copies still ahead for each letter. Skip letters already in the result. Before adding a letter, remove larger ones from the end of the result as long as they appear again later.

* Time: **O(n)** — each letter is added and removed at most once per copy.
* Space: **O(1)** — 26 counters and at most 26 letters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1081/v2/SmallestDistinctSubsequence.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1081/v2/SmallestDistinctSubsequenceTest.java` | JUnit 6 tests |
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

* [v1-try-all-subsequences](../v1-try-all-subsequences/README.md): Try all subsequences (`O(n · 2^n)` time, `O(n)` space)
