# 1383. Maximum Performance of a Team — v2: Fix the lowest efficiency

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

## Approach: Fix the lowest efficiency

> Take the engineers by falling efficiency and keep the k fastest so far.

**Sort by efficiency.** Going down, the current engineer has the lowest efficiency of all seen so far. The best team with this minimum has the `k` largest speeds among them, kept in a min-heap whose smallest speed is dropped when it gets too large. Compare with full `long` values and reduce only at the end.

* Time: **O(n log n)** — sorting and heap operations.
* Space: **O(n)** — order and heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1383/v2/MaxTeamPerformance.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1383/v2/MaxTeamPerformanceTest.java` | JUnit 6 tests |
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

* [v1-collect-candidates-per-minimum](../v1-collect-candidates-per-minimum/README.md): Collect candidates per minimum (`O(n² log n)` time, `O(n)` space)
