# 480. Sliding Window Median — v1: Sorted window

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sliding-window-median/)

## Problem

A window of size `k` slides over `nums` one step at a time. Return the median of each window (for even `k`, the mean of the two middle values).

**Example**
```
[1,3,-1,-3,5,3,6,7], k = 3   → [1,-1,-1,3,5,6]
[1,2,3,4,2,3,1,4,2], k = 3   → [2,3,3,3,2,3,2]
```

**Constraints**
* `1 <= k <= nums.length <= 10^5`

## Approach: Sorted window

> Keep the window as a sorted array; insert and delete with binary search.

**One sorted array.** The median can be read from the middle. Moving the window deletes one value and inserts another, shifting up to `k` elements.

* Time: **O(n · k)** — shifting elements in every step.
* Space: **O(k)** — the sorted window.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0480/v1/SlidingWindowMedian.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0480/v1/SlidingWindowMedianTest.java` | JUnit 6 tests |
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

* [v2-two-balanced-halves](../v2-two-balanced-halves/README.md): Two balanced halves (`O(n log k)` time, `O(k)` space)
