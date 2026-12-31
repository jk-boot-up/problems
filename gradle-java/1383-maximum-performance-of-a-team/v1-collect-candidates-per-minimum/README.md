# 1383. Maximum Performance of a Team — v1: Collect candidates per minimum

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-performance-of-a-team/)

## Problem

Choose at most `k` of `n` engineers. The performance is the sum of their speeds times the lowest efficiency among them. Return the largest performance modulo `10^9 + 7`.

**Example**
```
speed = [2,10,3,1,5,8], efficiency = [5,4,3,9,7,2]
k = 2 → 60   (speeds 10 and 5, efficiency 4)
k = 3 → 68
```

**Constraints**
* `1 <= k <= n <= 10^5`

## Approach: Collect candidates per minimum

> For each engineer as the minimum, sort the speeds of all who are at least as efficient.

**Direct solution.** For the efficiency of engineer `i`, everybody with at least this value is allowed. Take the `k` highest speeds among them.

* Time: **O(n² log n)** — a sort per engineer.
* Space: **O(n)** — the candidates.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1383/v1/MaxTeamPerformance.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1383/v1/MaxTeamPerformanceTest.java` | JUnit 6 tests |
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

* [v2-fix-the-lowest-efficiency](../v2-fix-the-lowest-efficiency/README.md): Fix the lowest efficiency (`O(n log n)` time, `O(n)` space)
