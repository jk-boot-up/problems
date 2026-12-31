# 2016. Maximum Difference Between Increasing Elements — v1: Compare all pairs

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-difference-between-increasing-elements/)

## Problem

Return the largest `nums[j] - nums[i]` with `i < j` and `nums[i] < nums[j]`, or -1.

**Example**
```
[7,1,5,4]  → 4
[9,4,3,2]  → -1
[1,5,2,10] → 9
```

**Constraints**
* `2 <= nums.length <= 1000`

## Approach: Compare all pairs

> Test each number with all later ones.

**Brute force.** Sufficient for 1000 numbers.

* Time: **O(n²)** — all pairs.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2016/v1/MaximumIncrease.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2016/v1/MaximumIncreaseTest.java` | JUnit 6 tests |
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

* [v2-remember-the-smallest-so-far](../v2-remember-the-smallest-so-far/README.md): Remember the smallest so far (`O(n)` time, `O(1)` space)
