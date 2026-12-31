# 2462. Total Cost to Hire K Workers — v1: Search the candidates each time

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/total-cost-to-hire-k-workers/)

## Problem

Hire exactly `k` workers in `k` sessions. In each session, choose the cheapest worker among the first `candidates` and the last `candidates`
remaining workers (ties go to the smaller index). Return the total cost.

**Example**
```
costs = [17,12,10,2,7,2,11,20,8], k = 3, candidates = 4 → 11
costs = [1,2,4,1], k = 3, candidates = 3               → 4
```

**Constraints**
* `1 <= k, candidates <= costs.length <= 10^5`

## Approach: Search the candidates each time

> Go through both ends of the list for every hire.

**Direct simulation.** Read the first and the last `candidates` workers and take the cheapest one. Comparing with "less than" from left to right chooses the smaller index for equal costs. The list closes the gap by itself.

* Time: **O(k · n)** — each round reads the candidates and moves the list.
* Space: **O(n)** — the list.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2462/v1/TotalCostToHire.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2462/v1/TotalCostToHireTest.java` | JUnit 6 tests |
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

* [v2-two-heaps-from-both-ends](../v2-two-heaps-from-both-ends/README.md): Two heaps from both ends (`O((k + candidates) log candidates)` time, `O(candidates)` space)
