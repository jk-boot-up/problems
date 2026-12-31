# 1931. Painting a Grid With Three Different Colors — v1: Cell by cell with a profile

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/painting-a-grid-with-three-different-colors/)

## Problem

Colour every cell of an `m × n` grid red, green or blue so that neighbouring cells differ. Return the number of ways modulo `10^9 + 7`.

**Example**
```
m = 1, n = 1 → 3
m = 1, n = 2 → 6
m = 5, n = 5 → 580986
```

**Constraints**
* `1 <= m <= 5`, `1 <= n <= 1000`

## Approach: Cell by cell with a profile

> Fill the grid in reading order and remember only the last m colours.

**Broken profile.** Going down each column, a new cell must differ from the cell above (the last colour) and from the one to its left (the colour `m` cells ago). A map from the last `m` colours to the number of ways is enough.

* Time: **O(m · n · 3^m)** — up to three extensions for each profile and cell.
* Space: **O(3^m)** — the profiles.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1931/v1/PaintGridThreeColors.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1931/v1/PaintGridThreeColorsTest.java` | JUnit 6 tests |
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

* [v2-one-column-at-a-time](../v2-one-column-at-a-time/README.md): One column at a time (`O(n · C²)` time, `O(C²)` space)
