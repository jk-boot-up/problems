# 6. Zigzag Conversion — v1: Fill a real grid

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Array / String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/zigzag-conversion/)

## Problem

Write the string `s` in a zigzag pattern on `numRows` rows (down the rows, then diagonally back up, and repeat), then read it
row by row. For `"PAYPALISHIRING"` with 3 rows:
```
P   A   H   N
A P L S I I G
Y   I   R
```
which reads `"PAHNAPLSIIGYIR"`.

**Example 1**
```
Input:  s = "PAYPALISHIRING", numRows = 4
Output: "PINALSIGYAHRPI"
```

**Example 2**
```
Input:  s = "A", numRows = 1
Output: "A"
```

**Constraints**
* `1 <= s.length <= 1000`, `1 <= numRows <= 1000`

## Approach: Fill a real grid

> Write the zigzag into a table and read it row by row.

**Draw the picture.** Go down one column, then diagonally up to the right, and again down. The table needs at most one column per character. Most of its cells stay empty, but all of them are read.

* Time: **O(n · r)** — all cells of the table; `r` is the number of rows.
* Space: **O(n · r)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0006/v1/ZigzagConversion.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0006/v1/ZigzagConversionTest.java` | JUnit 6 tests |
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

* [v2-row-simulation](../v2-row-simulation/README.md): Row simulation (`O(n)` time, `O(n)` space)
