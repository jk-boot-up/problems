# 1878. Get Biggest Three Rhombus Sums in a Grid — v2: Diagonal prefix sums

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

## Approach: Diagonal prefix sums

> With sums along both diagonal directions, each side of a rhombus takes one subtraction.

**Two prefix tables.** `down[r][c]` adds the values along the diagonal to the lower right up to this cell, `up[r][c]` along the diagonal to the lower left. A rhombus with center `(r, c)` and size `s` has four sides; subtract the corners that are counted twice. A sorted set keeps the three largest different sums.

* Time: **O(m · n · min(m, n))** — constant work for each center and size.
* Space: **O(m · n)** — two tables.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1878/v2/BiggestRhombusSums.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1878/v2/BiggestRhombusSumsTest.java` | JUnit 6 tests |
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

* [v1-walk-around-each-rhombus](../v1-walk-around-each-rhombus/README.md): Walk around each rhombus (`O(m · n · min(m, n)²)` time, `O(1)` space)
