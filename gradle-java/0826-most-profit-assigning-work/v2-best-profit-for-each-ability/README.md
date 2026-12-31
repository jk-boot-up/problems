# 826. Most Profit Assigning Work — v2: Best profit for each ability

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/most-profit-assigning-work/)

## Problem

Job `i` has `difficulty[i]` and `profit[i]`. A worker can do one job whose difficulty is at most their ability `worker[j]`; the same job can be done by several workers. Return the largest total profit.

**Example**
```
difficulty = [2,4,6,8,10], profit = [10,20,30,40,50], worker = [4,5,6,7] → 100
difficulty = [85,47,57], profit = [24,66,99], worker = [40,25,25]        → 0
```

**Constraints**
* up to `10^4` jobs and workers, values up to `10^5`

## Approach: Best profit for each ability

> A table tells for every ability the most profitable job that is not too difficult.

**Prefix maximum.** Workers do not compete for jobs, so each takes the best one they can do. `best[d]` first holds the highest profit of the jobs with difficulty exactly `d`; the running maximum turns it into "at most `d`".

* Time: **O(n + m + V)** — `V` is the largest ability.
* Space: **O(V)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0826/v2/MostProfitAssignment.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0826/v2/MostProfitAssignmentTest.java` | JUnit 6 tests |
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

* [v1-sort-jobs-and-workers](../v1-sort-jobs-and-workers/README.md): Sort jobs and workers (`O(n log n + m log m)` time, `O(n + m)` space)
