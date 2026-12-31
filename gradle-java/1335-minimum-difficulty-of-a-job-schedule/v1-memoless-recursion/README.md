# 1335. Minimum Difficulty of a Job Schedule — v1: Memoless recursion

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

## Approach: Memoless recursion

> Choose where the first day ends and solve the rest.

**Try every split.** `best(i, d)` puts jobs `i..j` on the first day, for each possible `j`, and adds the result for the rest with `d - 1` days.

* Time: **O(C(n, d))** — all ways to cut the jobs into `d` days, up to 2^n.
* Space: **O(d)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1335/v1/JobScheduleDifficulty.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1335/v1/JobScheduleDifficultyTest.java` | JUnit 6 tests |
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

* [v2-dp-over-the-last-day](../v2-dp-over-the-last-day/README.md): DP over the last day (`O(d · n²)` time, `O(n)` space)
* [v3-dp-with-a-monotonic-stack](../v3-dp-with-a-monotonic-stack/README.md): DP with a monotonic stack (`O(n · d)` time, `O(n)` space)
