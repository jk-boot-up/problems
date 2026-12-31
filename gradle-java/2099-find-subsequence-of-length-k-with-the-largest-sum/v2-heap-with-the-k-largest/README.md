# 2099. Find Subsequence of Length K With the Largest Sum — v2: Heap with the k largest

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-subsequence-of-length-k-with-the-largest-sum/)

## Problem

Return any subsequence of length `k` with the largest sum. The elements must keep their original order.

**Example**
```
[2,1,3,3], k = 2   → [3,3]
[-1,-2,3,4], k = 3 → [-1,3,4]
```

**Constraints**
* `1 <= k <= nums.length <= 1000`

## Approach: Heap with the k largest

> Keep the k largest elements with their indices, then restore the original order.

**Min-heap of indices.** Add each index to a heap ordered by value; when it holds more than `k`, remove the smallest. Sort the remaining indices and read off the values.

* Time: **O(n log k)** — one heap operation per element.
* Space: **O(k)** — the heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2099/v2/LargestSumSubsequence.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2099/v2/LargestSumSubsequenceTest.java` | JUnit 6 tests |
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

* [v1-remove-the-smallest-repeatedly](../v1-remove-the-smallest-repeatedly/README.md): Remove the smallest repeatedly (`O(n · (n - k))` time, `O(n)` space)
