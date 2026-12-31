# 805. Split Array With Same Average — v1: Meet in the middle

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/split-array-with-same-average/)

## Problem

Split `nums` into two non-empty arrays with the same average. Return whether this is possible.

**Example**
```
[1,2,3,4,5,6,7,8] → true   ([1,4,5,8] and [2,3,6,7])
[3,1]             → false
```

**Constraints**
* `1 <= nums.length <= 30`, `0 <= nums[i] <= 10^4`

## Approach: Meet in the middle

> Shift the numbers so that the average is 0, and combine the subset sums of both halves.

**Independent of the size of the numbers.** Replace `x` by `n · x - total`; now a part with sum 0 is wanted that is neither empty nor everything. List the sums of all subsets of the left half and look for the opposite of each sum of the right half. Taking all elements on both sides is excluded.

* Time: **O(2^(n/2))** — about 2 · 32768 subsets for 30 numbers.
* Space: **O(2^(n/2))** — the sums of the left half.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0805/v1/SplitSameAverage.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0805/v1/SplitSameAverageTest.java` | JUnit 6 tests |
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

* [v2-subset-sums-with-their-sizes](../v2-subset-sums-with-their-sizes/README.md): Subset sums with their sizes (`O(n · total)` time, `O(total)` space)
