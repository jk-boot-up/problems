# 1005. Maximize Sum Of Array After K Negations — v2: Counting sort by value

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximize-sum-of-array-after-k-negations/)

## Problem

Choose an element and negate it, exactly `k` times (the same one may be chosen repeatedly). Return the largest possible sum.

**Example**
```
[4,2,3], k = 1       → 5
[3,-1,0,2], k = 3    → 6
[2,-3,-1,5,-4], k = 2 → 13
```

**Constraints**
* `1 <= nums.length <= 10^4`, `-100 <= nums[i] <= 100`

## Approach: Counting sort by value

> Flip the smallest negative numbers first; a remaining odd flip costs the smallest absolute value.

**Buckets for values.** Go through the values from -100 to -1 and flip as many copies as `k` allows. If flips are left, all numbers are non-negative now: an even number of flips cancels out; an odd one makes the smallest number negative, which lowers the sum by twice its value.

* Time: **O(n)** — plus 201 buckets.
* Space: **O(1)** — 201 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1005/v2/SumAfterNegations.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1005/v2/SumAfterNegationsTest.java` | JUnit 6 tests |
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

* [v1-sort-and-flip](../v1-sort-and-flip/README.md): Sort and flip (`O(n log n)` time, `O(n)` space)
