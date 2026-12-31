# 540. Single Element in a Sorted Array — v2: Binary search on pairs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/single-element-in-a-sorted-array/)

## Problem

In the sorted array `nums` every value appears exactly twice except one, which appears once. Find it in O(log n) time and O(1) space.

**Example**
```
[1,1,2,3,3,4,4,8,8]   → 2
[3,3,7,7,10,11,11]    → 10
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Binary search on pairs

> Before the single element, pairs start at even indices; after it, at odd ones. Binary search for the switch.

**Parity tells the side.** Take an even `mid`. If `nums[mid] == nums[mid + 1]`, all pairs up to here are intact and the single element is to the right.
Otherwise the pattern is already broken, so it is at `mid` or to the left.

* Time: **O(log n)** — half the range disappears each time.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0540/v2/SingleElementSorted.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0540/v2/SingleElementSortedTest.java` | JUnit 6 tests |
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

* [v1-xor-everything](../v1-xor-everything/README.md): XOR everything (`O(n)` time, `O(1)` space)
