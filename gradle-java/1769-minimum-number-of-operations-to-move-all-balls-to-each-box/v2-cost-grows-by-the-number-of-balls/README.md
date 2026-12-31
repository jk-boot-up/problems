# 1769. Minimum Number of Operations to Move All Balls to Each Box — v2: Cost grows by the number of balls

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-operations-to-move-all-balls-to-each-box/)

## Problem

`boxes[i]` is `'1'` if box `i` holds a ball. One operation moves a ball to a neighbouring box. Return for each box how many operations bring all balls into it, always starting from the original state.

**Example**
```
"110"    → [1,1,3]
"001011" → [11,8,5,4,3,4]
```

**Constraints**
* `1 <= n <= 2000`

## Approach: Cost grows by the number of balls

> One box further, every ball on this side costs one operation more.

**Two directions.** From left to right: `balls` is the number of balls on the left, `cost` the operations to bring them here. For the next box, `cost` grows by `balls`. Do the same from the right and add both.

* Time: **O(n)** — two passes.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1769/v2/MoveAllBalls.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1769/v2/MoveAllBallsTest.java` | JUnit 6 tests |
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

* [v1-add-up-all-distances](../v1-add-up-all-distances/README.md): Add up all distances (`O(n²)` time, `O(1)` space)
