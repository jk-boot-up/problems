# 480. Sliding Window Median — v2: Two balanced halves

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

## Approach: Two balanced halves

> Keep the smaller half and the larger half of the window in two sorted sets; the median sits where they meet.

**Removable heaps.** A normal heap cannot delete an arbitrary element quickly, but a `TreeSet` of indices ordered by value can. `low` holds the smaller half and may have one element more than `high`. After adding and removing, move one element to restore the sizes. Use `long` for the mean, to avoid overflow.

* Time: **O(n log k)** — a constant number of set operations per step.
* Space: **O(k)** — both sets.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0480/v2/SlidingWindowMedian.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0480/v2/SlidingWindowMedianTest.java` | JUnit 6 tests |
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

* [v1-sorted-window](../v1-sorted-window/README.md): Sorted window (`O(n · k)` time, `O(k)` space)
