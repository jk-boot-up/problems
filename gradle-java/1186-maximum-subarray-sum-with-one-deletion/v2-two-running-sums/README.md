# 1186. Maximum Subarray Sum with One Deletion — v2: Two running sums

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

## Approach: Two running sums

> Follow the best sum that ends here, once without and once with a deletion.

**Two states.** `full` is the best sum that ends at the current element without a deletion. `cut` is the best with one deletion: either the current element is deleted (the old `full` remains), or an earlier one was (`cut + x`).

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1186/v2/MaximumSumOneDeletion.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1186/v2/MaximumSumOneDeletionTest.java` | JUnit 6 tests |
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

* [v1-best-sums-on-both-sides](../v1-best-sums-on-both-sides/README.md): Best sums on both sides (`O(n)` time, `O(n)` space)
