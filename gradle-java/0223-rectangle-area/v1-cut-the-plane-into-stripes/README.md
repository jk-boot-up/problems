# 223. Rectangle Area — v1: Cut the plane into stripes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/rectangle-area/)

## Problem

Two axis-aligned rectangles are given by their bottom-left `(ax1, ay1)`, `(bx1, by1)` and top-right `(ax2, ay2)`, `(bx2, by2)` corners.
Return the total area they cover.

**Example**
```
ax1=-3, ay1=0, ax2=3, ay2=4, bx1=0, by1=-1, bx2=9, by2=2 → 45
ax1=-2, ay1=-2, ax2=2, ay2=2, bx1=-2, by1=-2, bx2=2, by2=2 → 16
```

**Constraints**
* `-10^4 <= all coordinates <= 10^4`

## Approach: Cut the plane into stripes

> Sort all borders and add the area of each covered field.

**Compressed coordinates.** The two rectangles have at most four different borders in each direction, which gives nine fields. Each field lies completely inside or outside of a rectangle, so testing its lower left corner is enough. With `n` rectangles, the same idea costs O(n³).

* Time: **O(1)** — nine fields.
* Space: **O(1)** — eight borders.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0223/v1/RectangleArea.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0223/v1/RectangleAreaTest.java` | JUnit 6 tests |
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

* [v2-inclusion-exclusion](../v2-inclusion-exclusion/README.md): Inclusion–exclusion (`O(1)` time, `O(1)` space)
