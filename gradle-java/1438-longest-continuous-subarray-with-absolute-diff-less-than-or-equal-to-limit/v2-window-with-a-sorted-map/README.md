# 1438. Longest Continuous Subarray With Absolute Diff Less Than or Equal to Limit — v2: Window with a sorted map

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-continuous-subarray-with-absolute-diff-less-than-or-equal-to-limit/)

## Problem

Return the length of the longest non-empty subarray in which the absolute difference between **any** two elements is at most `limit`
(equivalently, `max - min <= limit`).

**Example**
```
nums = [8,2,4,7],         limit = 4 → 2   ([2,4] or [4,7])
nums = [10,1,2,4,7,2],    limit = 5 → 4   ([2,4,7,2])
nums = [4,2,2,2,4,4,2,2], limit = 0 → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Window with a sorted map

> A TreeMap knows the smallest and the largest number of the window.

**Sliding window.** Add the right number with its count. While the largest and smallest keys differ too much, remove numbers on the left. Each number enters and leaves once.

* Time: **O(n log n)** — one insertion and one removal per number.
* Space: **O(n)** — the numbers of the window.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1438/v2/LongestSubarrayWithinLimit.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1438/v2/LongestSubarrayWithinLimitTest.java` | JUnit 6 tests |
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

* [v1-extend-from-each-start](../v1-extend-from-each-start/README.md): Extend from each start (`O(n²)` time, `O(1)` space)
* [v3-window-with-max-min-deques](../v3-window-with-max-min-deques/README.md): Window with max/min deques (`O(n)` time, `O(n)` space)
