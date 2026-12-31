# 1679. Max Number of K-Sum Pairs — v2: Sort and close in

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-number-of-k-sum-pairs/)

## Problem

In one operation, remove two numbers whose sum is `k`. Return the maximum number of operations.

**Example**
```
nums = [1,2,3,4], k = 5   → 2
nums = [3,1,3,4,3], k = 6 → 1
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Sort and close in

> Two pointers from both ends find all pairs.

**Two pointers.** If the sum is too small, only a larger left number helps; if it is too large, only a smaller right one. A hit uses up both numbers.

* Time: **O(n log n)** — sorting; the walk is linear.
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1679/v2/MaxKSumPairs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1679/v2/MaxKSumPairsTest.java` | JUnit 6 tests |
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

* [v1-search-a-partner-each-time](../v1-search-a-partner-each-time/README.md): Search a partner each time (`O(n²)` time, `O(n)` space)
* [v3-hash-map-of-waiting-numbers](../v3-hash-map-of-waiting-numbers/README.md): Hash map of waiting numbers (`O(n)` time, `O(n)` space)
