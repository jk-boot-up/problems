# 1465. Maximum Area of a Piece of Cake After Horizontal and Vertical Cuts — v2: Largest gap in each direction

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-area-of-a-piece-of-cake-after-horizontal-and-vertical-cuts/)

## Problem

A cake of size `h × w` is cut completely at all given horizontal and vertical positions. Return the area of the largest piece modulo `10^9 + 7`.

**Example**
```
h = 5, w = 4, [1,2,4], [1,3] → 4
h = 5, w = 4, [3,1], [1]     → 6
```

**Constraints**
* `2 <= h, w <= 10^9`, up to `10^5` cuts per direction

## Approach: Largest gap in each direction

> The largest piece lies between the widest gap of horizontal and the widest gap of vertical cuts.

**Both directions are independent.** Every horizontal strip crosses every vertical one, so the largest height and the largest width appear together in one piece. Sort the cuts and look at neighbouring distances, including both edges. Multiply as `long` and take the remainder only at the end.

* Time: **O(n log n + m log m)** — sorting.
* Space: **O(n + m)** — sorted copies.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1465/v2/LargestCakePiece.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1465/v2/LargestCakePieceTest.java` | JUnit 6 tests |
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

* [v1-look-at-every-piece](../v1-look-at-every-piece/README.md): Look at every piece (`O(n · m)` time, `O(n + m)` space)
