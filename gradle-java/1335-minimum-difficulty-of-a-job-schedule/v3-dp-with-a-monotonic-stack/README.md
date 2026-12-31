# 1335. Minimum Difficulty of a Job Schedule — v3: DP with a monotonic stack

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-difficulty-of-a-job-schedule/)

## Problem

Jobs must be done in order, with at least one job on each of `d` days. A day is as hard as its hardest job. Return the smallest sum over all days, or -1 if there are fewer jobs than days.

**Example**
```
[6,5,4,3,2,1], d = 2 → 7
[9,9,9], d = 4       → -1
[1,1,1], d = 3       → 3
```

**Constraints**
* `1 <= jobDifficulty.length <= 300`, `1 <= d <= 10`

## Approach: DP with a monotonic stack

> When the last day's hardest job stays the same, extending the day costs nothing; a harder job merges the groups on a stack.

**One row per day.** `next[j]` is the best sum if today ends with job `j`. Either today has only job `j`, or it also includes earlier ones. The stack holds jobs with falling difficulty. If job `j` is harder than the job `i` on top, a day ending at `i` can be extended to `j` for `job[j] - job[i]` more; if the job on top is harder, extending to `j` is free.

* Time: **O(n · d)** — each job is pushed and popped once per day.
* Space: **O(n)** — rows and stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1335/v3/JobScheduleDifficulty.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1335/v3/JobScheduleDifficultyTest.java` | JUnit 6 tests |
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

* [v1-memoless-recursion](../v1-memoless-recursion/README.md): Memoless recursion (`O(C(n, d))` time, `O(d)` space)
* [v2-dp-over-the-last-day](../v2-dp-over-the-last-day/README.md): DP over the last day (`O(d · n²)` time, `O(n)` space)
