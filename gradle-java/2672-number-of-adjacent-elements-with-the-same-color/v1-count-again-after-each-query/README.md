# 2672. Number of Adjacent Elements With the Same Color — v1: Count again after each query

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-adjacent-elements-with-the-same-color/)

## Problem

`n` elements start uncoloured (0). Each query `[index, color]` colours one element. Return after each query how many neighbouring pairs have the same colour, not counting uncoloured elements.

**Example**
```
n = 4, queries = [[0,2],[1,2],[3,1],[1,1],[2,1]] → [0,1,1,0,2]
n = 1, queries = [[0,100000]]                    → [0]
```

**Constraints**
* up to `10^5` elements and queries

## Approach: Count again after each query

> Scan the whole array for equal neighbours each time.

**Brute force.** Colour the element and compare all neighbouring pairs.

* Time: **O(n · q)** — a scan per query.
* Space: **O(n)** — the colours.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2672/v1/AdjacentSameColor.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2672/v1/AdjacentSameColorTest.java` | JUnit 6 tests |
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

* [v2-update-only-the-two-neighbours](../v2-update-only-the-two-neighbours/README.md): Update only the two neighbours (`O(n + q)` time, `O(n)` space)
