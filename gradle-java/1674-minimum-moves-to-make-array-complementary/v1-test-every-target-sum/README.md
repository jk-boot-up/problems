# 1674. Minimum Moves to Make Array Complementary — v1: Test every target sum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-moves-to-make-array-complementary/)

## Problem

`n` is even. One move replaces an element with any number from 1 to `limit`. All sums `nums[i] + nums[n - 1 - i]` must become equal. Return the smallest number of moves.

**Example**
```
[1,2,4,3], limit = 4 → 1
[1,2,2,1], limit = 2 → 2
[1,2,1,2], limit = 2 → 0
```

**Constraints**
* `2 <= n <= 10^5`, `limit <= 10^5`

## Approach: Test every target sum

> Add up the moves of all pairs for each possible sum.

**Brute force.** For a target, a pair costs 0, 1 or 2 moves according to the same rules.

* Time: **O(n · limit)** — all pairs for all targets.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1674/v1/MakeComplementary.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1674/v1/MakeComplementaryTest.java` | JUnit 6 tests |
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

* [v2-difference-array-over-the-target-sum](../v2-difference-array-over-the-target-sum/README.md): Difference array over the target sum (`O(n + limit)` time, `O(limit)` space)
