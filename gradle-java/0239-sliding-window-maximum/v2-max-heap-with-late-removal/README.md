# 239. Sliding Window Maximum — v2: Max-heap with late removal

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sliding-window-maximum/)

## Problem

A window of size `k` slides over `nums` from left to right. Return the maximum of each window position.

**Example**
```
nums = [1,3,-1,-3,5,3,6,7], k = 3 → [3,3,5,5,6,7]
```

**Constraints**
* `1 <= k <= nums.length <= 10^5`

## Approach: Max-heap with late removal

> The largest number is on top; remove it only when it lies outside the window.

**Heap of indices.** Add each index, ordered by its number. Before reading the maximum, remove the top as long as its index is left of the window. Smaller old numbers may stay in the heap; they do no harm.

* Time: **O(n log n)** — each index is added and removed at most once.
* Space: **O(n)** — the heap may keep old indices.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0239/v2/SlidingWindowMaximum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0239/v2/SlidingWindowMaximumTest.java` | JUnit 6 tests |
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

* [v1-search-every-window](../v1-search-every-window/README.md): Search every window (`O(n · k)` time, `O(1)` space)
* [v3-monotonic-deque](../v3-monotonic-deque/README.md): Monotonic deque (`O(n)` time, `O(k)` space)
