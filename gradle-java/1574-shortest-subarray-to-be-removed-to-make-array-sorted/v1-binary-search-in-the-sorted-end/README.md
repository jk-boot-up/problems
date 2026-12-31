# 1574. Shortest Subarray to be Removed to Make Array Sorted — v1: Binary search in the sorted end

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-subarray-to-be-removed-to-make-array-sorted/)

## Problem

Remove one subarray (possibly empty) so that the remaining elements never fall. Return its smallest length.

**Example**
```
[1,2,3,10,4,2,3,5] → 3   (remove [10,4,2])
[5,4,3,2,1]        → 4
[1,2,3]            → 0
```

**Constraints**
* `1 <= arr.length <= 10^5`

## Approach: Binary search in the sorted end

> For each element of the sorted beginning, search its partner.

**Independent searches.** The end is sorted, so the first value that is at least `arr[left]` can be found by binary search.

* Time: **O(n log n)** — one search per element of the beginning.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1574/v1/ShortestSubarrayToRemove.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1574/v1/ShortestSubarrayToRemoveTest.java` | JUnit 6 tests |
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

* [v2-join-a-prefix-and-a-suffix](../v2-join-a-prefix-and-a-suffix/README.md): Join a prefix and a suffix (`O(n)` time, `O(1)` space)
