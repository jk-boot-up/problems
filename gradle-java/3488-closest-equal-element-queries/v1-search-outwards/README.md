# 3488. Closest Equal Element Queries — v1: Search outwards

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/closest-equal-element-queries/)

## Problem

`nums` is circular. For each query index `q`, return the smallest distance to another index with the same value, or `-1` if there is none.

**Example**
```
[1,3,1,4,1,3,2], queries [0,3,5] → [2,-1,3]
[1,2,3,4], queries [0,1,2,3]     → [-1,-1,-1,-1]
```

**Constraints**
* up to `10^5` numbers and queries

## Approach: Search outwards

> From each query index, look at distance 1, 2, 3, … on both sides.

**Brute force.** Half a round is enough, because then both sides meet.

* Time: **O(q · n)** — up to `n / 2` steps per query.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3488/v1/ClosestEqualElement.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3488/v1/ClosestEqualElementTest.java` | JUnit 6 tests |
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

* [v2-two-rounds-in-each-direction](../v2-two-rounds-in-each-direction/README.md): Two rounds in each direction (`O(n + q)` time, `O(n)` space)
