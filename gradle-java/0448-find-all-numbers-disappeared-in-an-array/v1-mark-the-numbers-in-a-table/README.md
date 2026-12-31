# 448. Find All Numbers Disappeared in an Array — v1: Mark the numbers in a table

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/)

## Problem

`nums` has `n` values in `[1, n]`. Return every number in `[1, n]` that does not appear.

**Example**
```
[4,3,2,7,8,2,3,1] → [5,6],   [1,1] → [2]
```

**Constraints**
* `1 <= n <= 10^5`

**Follow-up:** no extra space (the output does not count).

## Approach: Mark the numbers in a table

> Write down which numbers occur and collect the others.

**Presence table.** The numbers lie between 1 and `n`, so a boolean array is enough.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0448/v1/FindDisappearedNumbers.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0448/v1/FindDisappearedNumbersTest.java` | JUnit 6 tests |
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

* [v2-sign-marking-in-place](../v2-sign-marking-in-place/README.md): Sign marking in place (`O(n)` time, `O(1)` space)
