# 1498. Number of Subsequences That Satisfy the Given Sum Condition — v1: Fixed smallest number

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-subsequences-that-satisfy-the-given-sum-condition/)

## Problem

Count the non-empty subsequences of `nums` whose `min + max <= target`. Return the count modulo `10^9 + 7`.

**Example**
```
nums = [3,5,6,7],     target = 9  → 4    ([3], [3,5], [3,5,6], [3,6])
nums = [3,3,6,8],     target = 10 → 6
nums = [2,3,3,4,6,7], target = 12 → 61
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i], target <= 10^6`

## Approach: Fixed smallest number

> For each smallest number, double the ways for every number that fits.

**Sort and scan.** Only the smallest and the largest number count, so the order does not matter. With `nums[i]` as the smallest one, each later number that fits together with it may be taken or not, which doubles the number of ways.

* Time: **O(n²)** — a scan for each start.
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1498/v1/NumSubseqSumCondition.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1498/v1/NumSubseqSumConditionTest.java` | JUnit 6 tests |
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

* [v2-sort-two-pointers-powers-of-two](../v2-sort-two-pointers-powers-of-two/README.md): Sort, two pointers, powers of two (`O(n log n)` time, `O(n)` space)
