# 1502. Can Make Arithmetic Progression From Sequence — v1: Sort and compare

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence/)

## Problem

Return whether the numbers can be reordered so that all neighbours have the same difference.

**Example**
```
[3,5,1] → true
[1,2,4] → false
```

**Constraints**
* `2 <= arr.length <= 1000`

## Approach: Sort and compare

> In a progression, the sorted order has equal differences.

**Direct solution.** Sort a copy and compare each difference with the first one.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1502/v1/ArithmeticProgression.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1502/v1/ArithmeticProgressionTest.java` | JUnit 6 tests |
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

* [v2-put-each-number-at-its-place](../v2-put-each-number-at-its-place/README.md): Put each number at its place (`O(n)` time, `O(1)` space)
