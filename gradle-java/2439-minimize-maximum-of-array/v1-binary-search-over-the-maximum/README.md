# 2439. Minimize Maximum of Array — v1: Binary search over the maximum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimize-maximum-of-array/)

## Problem

One operation chooses an index `i > 0` with `nums[i] > 0`, decreases `nums[i]` by 1 and increases `nums[i-1]` by 1. Return the smallest possible maximum after any number of operations.

**Example**
```
[3,7,1,6] → 5
[10,1]    → 10
```

**Constraints**
* up to `10^5` numbers up to `10^9`

## Approach: Binary search over the maximum

> Test a limit by pushing everything above it to the left.

**Test from the right.** For a limit, go from right to left and carry the excess to the left neighbour. The limit is possible if the first number stays within it.

* Time: **O(n log V)** — `V` is the largest number; one pass per test.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2439/v1/MinimizeMaximum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2439/v1/MinimizeMaximumTest.java` | JUnit 6 tests |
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

* [v2-average-of-each-prefix](../v2-average-of-each-prefix/README.md): Average of each prefix (`O(n)` time, `O(1)` space)
