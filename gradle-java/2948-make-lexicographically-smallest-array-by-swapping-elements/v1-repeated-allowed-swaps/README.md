# 2948. Make Lexicographically Smallest Array by Swapping Elements — v1: Repeated allowed swaps

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/make-lexicographically-smallest-array-by-swapping-elements/)

## Problem

You may swap `nums[i]` and `nums[j]` if they differ by at most `limit`, any number of times. Return the smallest array (compared from the left) you can reach.

**Example**
```
[1,5,3,9,8], limit = 2       → [1,3,5,8,9]
[1,7,6,18,2,1], limit = 3    → [1,6,7,18,1,2]
[1,7,28,19,10], limit = 3    → [1,7,28,19,10]
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i], limit <= 10^9`

## Approach: Repeated allowed swaps

> Swap a pair whenever that moves a smaller value to the left, until nothing changes.

**Bubble towards the best.** Compare all pairs `i < j`; if `nums[i] > nums[j]` and the swap is allowed, do it. When a full round changes nothing, every group is sorted within its positions.

* Time: **O(n³)** — up to n rounds over all pairs.
* Space: **O(1)** — besides the copy that is returned.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2948/v1/SmallestArrayBySwapping.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2948/v1/SmallestArrayBySwappingTest.java` | JUnit 6 tests |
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

* [v2-sort-and-cut-into-groups](../v2-sort-and-cut-into-groups/README.md): Sort and cut into groups (`O(n log n)` time, `O(n)` space)
