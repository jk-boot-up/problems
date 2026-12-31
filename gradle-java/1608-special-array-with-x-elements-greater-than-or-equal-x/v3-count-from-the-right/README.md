# 1608. Special Array With X Elements Greater Than or Equal X — v3: Count from the right

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/special-array-with-x-elements-greater-than-or-equal-x/)

## Problem

Return the number `x` for which exactly `x` numbers of the array are greater than or equal to `x`, or `-1`. There is at most one such `x`.

**Example**
```
[3,5]       → 2
[0,0]       → -1
[0,4,3,0,4] → 3
```

**Constraints**
* `1 <= n <= 100`, values up to `1000`

## Approach: Count from the right

> x can be at most n, so count the numbers by value and add up from the top.

**Buckets.** Numbers above `n` can be counted as `n`, because `x` is never larger than `n`. Going down from `x = n`, `atLeast` grows by the numbers with exactly this value. If it equals `x`, the answer is found.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the buckets.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1608/v3/SpecialArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1608/v3/SpecialArrayTest.java` | JUnit 6 tests |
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

* [v1-try-each-x](../v1-try-each-x/README.md): Try each x (`O(n²)` time, `O(1)` space)
* [v2-sort-and-compare](../v2-sort-and-compare/README.md): Sort and compare (`O(n log n)` time, `O(n)` space)
