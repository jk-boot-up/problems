# 2418. Sort the People — v1: Count the taller people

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

## Approach: Count the taller people

> The place of each person is the number of taller people.

**Rank by counting.** All heights differ, so every person gets a different place. No sorting is needed.

* Time: **O(n²)** — compare everybody with everybody.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2418/v1/SortPeople.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2418/v1/SortPeopleTest.java` | JUnit 6 tests |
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

* [v2-sort-the-indices](../v2-sort-the-indices/README.md): Sort the indices (`O(n log n)` time, `O(n)` space)
