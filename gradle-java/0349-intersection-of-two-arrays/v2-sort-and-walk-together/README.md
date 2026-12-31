# 349. Intersection of Two Arrays — v2: Sort and walk together

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/intersection-of-two-arrays/)

## Problem

Return the distinct values present in both `nums1` and `nums2`, in any order.

**Example**
```
[1,2,2,1], [2,2] → [2],   [4,9,5], [9,4,9,8,4] → [9,4]
```

**Constraints**
* `1 <= length <= 1000`

## Approach: Sort and walk together

> Two pointers move through both sorted arrays.

**Merge pattern.** The smaller number cannot be in the other array any more, so its pointer moves on. Equal numbers are a hit; it counts only if it differs from the last result.

* Time: **O(m log m + n log n)** — sorting; the walk is linear.
* Space: **O(m + n)** — sorted copies.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0349/v2/IntersectionOfTwoArrays.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0349/v2/IntersectionOfTwoArraysTest.java` | JUnit 6 tests |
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

* [v1-compare-everything](../v1-compare-everything/README.md): Compare everything (`O(m · n)` time, `O(1)` space)
* [v3-hash-sets](../v3-hash-sets/README.md): Hash sets (`O(m + n)` time, `O(m)` space)
