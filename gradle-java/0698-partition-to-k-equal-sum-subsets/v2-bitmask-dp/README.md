# 698. Partition to K Equal Sum Subsets — v2: Bitmask DP

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partition-to-k-equal-sum-subsets/)

## Problem

Return whether `nums` can be divided into `k` non-empty subsets with equal sums.

**Example**
```
[4,3,2,3,5,2,1], k = 4 → true
[1,2,3,4], k = 3       → false
```

**Constraints**
* `1 <= k <= nums.length <= 16`

## Approach: Bitmask DP

> Fill the subsets one after another; the numbers used so far already tell how full the current one is.

**A set of used numbers is enough.** If a set of numbers can be placed by filling subsets in turn, the current subset holds `sum % target`. `fill[mask]` stores that value, or -1 if the mask cannot be reached. Add any unused number that does not overflow the current subset.

* Time: **O(n · 2^n)** — each mask with each number.
* Space: **O(2^n)** — one entry per mask.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0698/v2/PartitionKSubsets.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0698/v2/PartitionKSubsetsTest.java` | JUnit 6 tests |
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

* [v1-backtracking-into-k-buckets](../v1-backtracking-into-k-buckets/README.md): Backtracking into k buckets (`O(k^n)` time, `O(n + k)` space)
