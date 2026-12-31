# 1723. Find Minimum Time to Finish All Jobs — v1: Assign job by job

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-minimum-time-to-finish-all-jobs/)

## Problem

Assign each job to exactly one of `k` workers. Return the smallest possible maximum working time of a worker.

**Example**
```
[3,2,3], k = 3     → 3
[1,2,4,7,8], k = 2 → 11   (1+2+8 and 4+7)
```

**Constraints**
* `1 <= k <= n <= 12`

## Approach: Assign job by job

> Give each job to every worker and stop when the time is not better than the best one.

**Backtracking with a bound.** Long jobs first. A worker with the same time as an earlier one brings nothing new. Ways that already reach the best known time are cut off.

* Time: **O(k^n)** — in the worst case; the bounds remove most of it.
* Space: **O(n + k)** — recursion depth and times.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1723/v1/FinishAllJobs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1723/v1/FinishAllJobsTest.java` | JUnit 6 tests |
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

* [v2-split-off-one-worker-s-jobs](../v2-split-off-one-worker-s-jobs/README.md): Split off one worker's jobs (`O(k · 3^n)` time, `O(2^n)` space)
