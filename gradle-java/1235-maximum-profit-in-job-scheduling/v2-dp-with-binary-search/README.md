# 1235. Maximum Profit in Job Scheduling — v2: DP with binary search

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-profit-in-job-scheduling/)

## Problem

Job `i` runs from `startTime[i]` to `endTime[i]` and pays `profit[i]`. Choose jobs that do not overlap (one may start exactly when another
ends) and return the maximum total profit.

**Example**
```
start = [1,2,3,3],   end = [3,4,5,6],    profit = [50,10,40,70]       → 120
start = [1,2,3,4,6], end = [3,5,10,6,9], profit = [20,20,100,70,60]   → 150
start = [1,1,1],     end = [2,3,4],      profit = [5,6,4]             → 6
```

**Constraints**
* `1 <= n <= 5 * 10^4`, `1 <= start < end <= 10^9`

## Approach: DP with binary search

> Sort jobs by end time; each job either is skipped or adds its profit to the best result ending no later than its start.

**Take it or leave it.** Sort by end time and let `dp[i]` be the best profit using the first `i` jobs. Skipping job `i` gives `dp[i - 1]`.
Taking it gives its profit plus `dp[j]`, where `j` is how many jobs end at or before its start. The end times are sorted, so binary search
finds `j`.

* Time: **O(n log n)** — sorting, then one binary search per job.
* Space: **O(n)** — the order and the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1235/v2/JobScheduling.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1235/v2/JobSchedulingTest.java` | JUnit 6 tests |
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

* [v1-dp-scanning-earlier-jobs](../v1-dp-scanning-earlier-jobs/README.md): DP scanning earlier jobs (`O(n²)` time, `O(n)` space)
