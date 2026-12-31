# 1235. Maximum Profit in Job Scheduling — v1: DP scanning earlier jobs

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

## Approach: DP scanning earlier jobs

> Sort by start time and, for each job from the last backwards, scan forward for the next compatible job.

**Best from here on.** After sorting by start time, `best[i]` is the most profit from jobs `i..n-1`. For each job walk forward until one starts
at or after its end, then compare taking it with skipping it.

* Time: **O(n²)** — the forward walk can cross all later jobs.
* Space: **O(n)** — order and table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1235/v1/JobScheduling.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1235/v1/JobSchedulingTest.java` | JUnit 6 tests |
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

* [v2-dp-with-binary-search](../v2-dp-with-binary-search/README.md): DP with binary search (`O(n log n)` time, `O(n)` space)
