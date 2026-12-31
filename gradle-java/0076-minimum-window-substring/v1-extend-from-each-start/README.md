# 76. Minimum Window Substring — v1: Extend from each start

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-window-substring/)

## Problem

Given strings `s` and `t`, return the **shortest substring** of `s` that contains every character of `t` (including duplicates).
Return `""` if there is none. The answer is unique when it exists.

**Example 1**
```
Input:  s = "ADOBECODEBANC", t = "ABC"
Output: "BANC"
```

**Example 2**
```
Input:  s = "a", t = "a"
Output: "a"
```

**Example 3**
```
Input:  s = "a", t = "aa"
Output: ""
```

**Constraints**
* `1 <= s.length, t.length <= 10^5`; upper- and lower-case letters.

## Approach: Extend from each start

> For every start, go right until all letters are found.

**Brute force.** Count down the needed letters from each start index. As soon as nothing is missing, this is the shortest window for this start.

* Time: **O(m²)** — up to `m` steps for each of the `m` starts, `m` is the length of `s`.
* Space: **O(1)** — 128 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0076/v1/MinimumWindowSubstring.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0076/v1/MinimumWindowSubstringTest.java` | JUnit 6 tests |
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

* [v2-sliding-window-with-counts](../v2-sliding-window-with-counts/README.md): Sliding window with counts (`O(m + n)` time, `O(1)` space)
