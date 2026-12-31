# 2418. Sort the People — v2: Sort the indices

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Sorting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sort-the-people/)

## Problem

`names[i]` has the height `heights[i]`; all heights differ. Return the names from tallest to shortest.

**Example**
```
["Mary","John","Emma"], [180,165,170] → ["Mary","Emma","John"]
["Alice","Bob","Bob"], [155,185,150]  → ["Bob","Alice","Bob"]
```

**Constraints**
* up to `1000` people

## Approach: Sort the indices

> Sort indices by height, then read the names in this order.

**Keep both arrays together.** Sorting indices avoids pairs and leaves the input unchanged. A map from name to height would fail, since names can repeat.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the indices.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2418/v2/SortPeople.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2418/v2/SortPeopleTest.java` | JUnit 6 tests |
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

* [v1-count-the-taller-people](../v1-count-the-taller-people/README.md): Count the taller people (`O(n²)` time, `O(1)` space)
