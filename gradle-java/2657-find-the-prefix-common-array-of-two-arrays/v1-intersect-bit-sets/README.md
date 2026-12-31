# 2657. Find the Prefix Common Array of Two Arrays — v1: Intersect bit sets

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-prefix-common-array-of-two-arrays/)

## Problem

`A` and `B` are permutations of `1 … n`. Return the array `C` in which `C[i]` is the number of values that occur in both `A[0..i]` and `B[0..i]`.

**Example**
```
A = [1,3,2,4], B = [3,1,2,4] → [0,2,3,4]
A = [2,3,1], B = [3,1,2]     → [0,1,3]
```

**Constraints**
* `1 <= n <= 50`

## Approach: Intersect bit sets

> Represent both prefixes as bits and count the common ones.

**Up to 63 values.** Every prefix is a `long` with one bit per value. The AND of both holds the common values; `bitCount` counts them. The limit of 50 makes this possible.

* Time: **O(n)** — constant work per index.
* Space: **O(1)** — two numbers besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2657/v1/PrefixCommonArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2657/v1/PrefixCommonArrayTest.java` | JUnit 6 tests |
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

* [v2-count-numbers-seen-twice](../v2-count-numbers-seen-twice/README.md): Count numbers seen twice (`O(n)` time, `O(n)` space)
