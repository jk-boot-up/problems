# 1975. Maximum Matrix Sum — v2: Parity of the negative numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-matrix-sum/)

## Problem

One operation multiplies two neighbouring numbers of the matrix by `-1`. Return the largest possible sum after any number of operations.

**Example**
```
[[1,-1],[-1,1]]              → 4
[[1,2,3],[-1,-2,-3],[1,2,3]] → 16
```

**Constraints**
* `2 <= n <= 250`, values from `-10^5` to `10^5`

## Approach: Parity of the negative numbers

> Minus signs can be moved anywhere and removed in pairs, so at most one remains.

**Invariant.** A chain of operations changes the sign of any two numbers. So with an even count of negative numbers, all become positive. With an odd count, one minus sign remains; put it on the number with the smallest absolute value. This costs twice its value. A 0 takes the sign for free, and the formula covers this too.

* Time: **O(n²)** — each number once.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1975/v2/MaximumMatrixSum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1975/v2/MaximumMatrixSumTest.java` | JUnit 6 tests |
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

* [v1-best-sums-for-both-parities](../v1-best-sums-for-both-parities/README.md): Best sums for both parities (`O(n²)` time, `O(1)` space)
