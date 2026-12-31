# 1095. Find in Mountain Array — v2: Three binary searches

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-in-mountain-array/)

## Problem

A mountain array rises strictly to a peak and then falls strictly. It can only be read by `get(index)` and `length()`, with at most 100 calls of `get`. Return the smallest index with the value `target`, or -1.

**Example**
```
[1,2,3,4,5,3,1], target = 3 → 2
[0,1,2,4,2,1], target = 3   → -1
```

**Constraints**
* `3 <= length <= 10^4`

## Approach: Three binary searches

> Find the peak first, then search the rising and the falling side.

**Peak, left, right.** Compare neighbours to find the peak: if `get(m) < get(m + 1)`, it lies to the right. Search the rising part up to the peak; only if the target is not there, search the falling part with the comparison reversed. This takes at most about 14 · 4 calls.

* Time: **O(log n)** — three binary searches.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1095/v2/FindInMountainArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1095/v2/FindInMountainArrayTest.java` | JUnit 6 tests |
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

* [v1-read-from-the-left](../v1-read-from-the-left/README.md): Read from the left (`O(n)` time, `O(1)` space)
