# 424. Longest Repeating Character Replacement — v1: Extend from each start

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-repeating-character-replacement/)

## Problem

You may change at most `k` characters of `s` (uppercase letters). Return the length of the longest substring containing a single
repeated letter after the changes.

**Example**
```
s = "ABAB", k = 2 → 4,   s = "AABABBA", k = 1 → 4
```

**Constraints**
* `1 <= s.length <= 10^5`; `0 <= k <= s.length`

## Approach: Extend from each start

> Count letters while going right, and stop when too many must be replaced.

**Brute force.** In a part, all letters except the most frequent one must be replaced. The largest count can be updated with each new letter.

* Time: **O(n²)** — up to `n` steps per start.
* Space: **O(1)** — 26 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0424/v1/LongestRepeatingReplacement.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0424/v1/LongestRepeatingReplacementTest.java` | JUnit 6 tests |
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

* [v2-sliding-window-with-max-count](../v2-sliding-window-with-max-count/README.md): Sliding window with max count (`O(n)` time, `O(1)` space)
