# 1626. Best Team With No Conflicts — v1: Look at all earlier players

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Fenwick Tree &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/best-team-with-no-conflicts/)

## Problem

A team must not contain a younger player with a strictly higher score than an older one; equal ages never conflict. Return the largest total score of a team.

**Example**
```
scores = [1,3,5,10,15], ages = [1,2,3,4,5] → 34
scores = [4,5,6,5], ages = [2,1,2,1]       → 16
scores = [1,2,3,5], ages = [8,9,10,1]      → 6
```

**Constraints**
* up to `1000` players, scores up to `10^6`

## Approach: Look at all earlier players

> Like the longest increasing subsequence, but with sums.

**Quadratic DP.** In the sorted order, `team[i]` is the score of player `i` plus the best `team[j]` of an earlier player with a score that is not higher.

* Time: **O(n²)** — all earlier players for each one.
* Space: **O(n)** — order and table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1626/v1/BestTeam.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1626/v1/BestTeamTest.java` | JUnit 6 tests |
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

* [v2-prefix-maxima-in-a-fenwick-tree](../v2-prefix-maxima-in-a-fenwick-tree/README.md): Prefix maxima in a Fenwick tree (`O(n log n)` time, `O(n)` space)
