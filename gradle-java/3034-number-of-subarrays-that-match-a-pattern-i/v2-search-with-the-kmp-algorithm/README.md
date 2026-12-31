# 3034. Number of Subarrays That Match a Pattern I — v2: Search with the KMP algorithm

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-subarrays-that-match-a-pattern-i/)

## Problem

`pattern[k]` is 1, 0 or -1 for "next element is larger, equal, smaller". Return how many subarrays of `nums` of length `m + 1` match the pattern of length `m`.

**Example**
```
[1,2,3,4,5,6], pattern = [1,1]       → 4
[1,4,4,1,3,5,5,3], pattern = [1,0,-1] → 2
```

**Constraints**
* `2 <= n <= 100`, `1 <= m < n`

## Approach: Search with the KMP algorithm

> Compare neighbours to get a sequence of -1, 0 and 1 and search the pattern in it.

**String matching.** The signs of the differences form a "text" in which the pattern is searched. KMP precomputes for every pattern prefix the longest proper prefix that is also its suffix; after a mismatch or a hit, the search goes on from there without moving back in the text.

* Time: **O(n + m)** — the text pointer never goes back.
* Space: **O(m)** — the border table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3034/v2/MatchPattern.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3034/v2/MatchPatternTest.java` | JUnit 6 tests |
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

* [v1-compare-at-every-start](../v1-compare-at-every-start/README.md): Compare at every start (`O(n · m)` time, `O(1)` space)
