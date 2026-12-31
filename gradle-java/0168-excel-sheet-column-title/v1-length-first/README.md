# 168. Excel Sheet Column Title — v1: Length first

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/excel-sheet-column-title/)

## Problem

Given a positive integer `columnNumber`, return its column title as it appears in a spreadsheet: `1 → A`, `26 → Z`, `27 → AA`,
`28 → AB`, …

**Example**
```
1   → "A"
28  → "AB"
701 → "ZY"
```

**Constraints**
* `1 <= columnNumber <= 2^31 - 1`

## Approach: Length first

> Subtract all shorter titles, then convert as a usual number in base 26.

**Groups by length.** There are 26 titles with one letter, 26² with two, and so on. After all shorter groups are subtracted, the rest is the index inside the group, counted from 0. This index is an ordinary number in base 26 with a fixed number of places, where A stands for 0.

* Time: **O(log n)** — one step per letter.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0168/v1/ExcelColumnTitle.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0168/v1/ExcelColumnTitleTest.java` | JUnit 6 tests |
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

* [v2-bijective-base-26](../v2-bijective-base-26/README.md): Bijective base-26 (`O(log₂₆ n)` time, `O(1)` space)
