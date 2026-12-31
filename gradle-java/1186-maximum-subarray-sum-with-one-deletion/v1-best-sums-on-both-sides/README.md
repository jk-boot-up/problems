# 1186. Maximum Subarray Sum with One Deletion — v1: Best sums on both sides

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Kadane's Algorithm &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-subarray-sum-with-one-deletion/)

## Problem

Return the largest sum of a non-empty subarray from which at most one element may be deleted; at least one element must remain.

**Example**
```
[1,-2,0,3]    → 4   (delete -2)
[1,-2,-2,3]   → 3
[-1,-1,-1,-1] → -1
```

**Constraints**
* `1 <= arr.length <= 10^5`

## Approach: Best sums on both sides

> Compute the best sum ending before and starting after each element, and join them without it.

**Kadane twice.** `end[i]` is the best sum that ends at `i`, `start[i]` the best that begins at `i`. Deleting `i` gives `end[i - 1] + start[i + 1]`. Without a deletion, the answer is the largest `end[i]`.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1186/v1/MaximumSumOneDeletion.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1186/v1/MaximumSumOneDeletionTest.java` | JUnit 6 tests |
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

* [v2-two-running-sums](../v2-two-running-sums/README.md): Two running sums (`O(n)` time, `O(1)` space)
