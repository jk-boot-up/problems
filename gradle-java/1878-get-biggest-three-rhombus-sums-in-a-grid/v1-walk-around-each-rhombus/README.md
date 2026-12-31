# 1878. Get Biggest Three Rhombus Sums in a Grid — v1: Walk around each rhombus

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/get-biggest-three-rhombus-sums-in-a-grid/)

## Problem

A rhombus is a square turned by 45 degrees with its corners in cells of the grid; its sum contains only the border. A single cell is a rhombus of size 0. Return the three largest different sums in descending order, or all if there are fewer.

**Example**
```
[[1,2,3],[4,5,6],[7,8,9]] → [20,9,8]
[[7,7,7]]                 → [7]
```

**Constraints**
* up to `50 × 50` values

## Approach: Walk around each rhombus

> Add up the border cell by cell.

**Brute force.** Begin at the top corner and walk along the four sides.

* Time: **O(m · n · min(m, n)²)** — the border length grows with the size: a fourth power for a square grid.
* Space: **O(1)** — the three best sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1878/v1/BiggestRhombusSums.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1878/v1/BiggestRhombusSumsTest.java` | JUnit 6 tests |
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

* [v2-diagonal-prefix-sums](../v2-diagonal-prefix-sums/README.md): Diagonal prefix sums (`O(m · n · min(m, n))` time, `O(m · n)` space)
