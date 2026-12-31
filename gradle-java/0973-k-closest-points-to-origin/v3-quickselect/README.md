# 973. K Closest Points to Origin — v3: Quickselect

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/k-closest-points-to-origin/)

## Problem

Return the `k` points closest to the origin `(0, 0)` by Euclidean distance, in any order.

**Example**
```
points = [[1,3],[-2,2]], k = 1          → [[-2,2]]
points = [[3,3],[5,-1],[-2,4]], k = 2   → [[3,3],[-2,4]]
```

**Constraints**
* `1 <= k <= points.length <= 10^4`

## Approach: Quickselect

> Split by a pivot distance and continue only on the side with position k.

**Partition.** Move points that are closer than the pivot to the front. If the pivot lands at position `k`, the first `k` points are the closest ones. Otherwise, only one side is examined further. The order inside does not matter.

* Time: **O(n)** — on average with a random pivot; O(n²) in the worst case.
* Space: **O(1)** — the points are swapped in the array.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0973/v3/KClosestPoints.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0973/v3/KClosestPointsTest.java` | JUnit 6 tests |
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

* [v1-sort-all-points](../v1-sort-all-points/README.md): Sort all points (`O(n log n)` time, `O(n)` space)
* [v2-max-heap-of-size-k](../v2-max-heap-of-size-k/README.md): Max-heap of size k (`O(n log k)` time, `O(k)` space)
