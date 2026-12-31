# 3399. Smallest Substring With Identical Characters II — v2: Search the allowed length

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-substring-with-identical-characters-ii/)

## Problem

Flip at most `numOps` characters of the binary string `s`. Return the smallest possible length of the longest group of equal characters.

**Example**
```
"000001", numOps = 1 → 2
"0000", numOps = 2   → 1
"0101", numOps = 0   → 1
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Search the allowed length

> For an allowed length, the number of necessary changes is easy to count.

**Two cases.** Length 1 means that the string alternates: compare it with `0101…`; the differences, or all others, must be flipped. For length `L >= 2`, a group of `g` characters needs `g / (L + 1)` flips: flip every `(L + 1)`-th one. If the group ends exactly there, flip the last but one, so that no neighbour group grows. More length never needs more flips, so search it by bisection.

* Time: **O(n log n)** — one pass per round.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3399/v2/ShortestIdenticalRun.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3399/v2/ShortestIdenticalRunTest.java` | JUnit 6 tests |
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

* [v1-split-the-longest-group](../v1-split-the-longest-group/README.md): Split the longest group (`O(n + k log n)` time, `O(n)` space)
