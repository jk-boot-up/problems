# 2598. Smallest Missing Non-negative Integer After Operations — v1: Search an element for each number

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-missing-non-negative-integer-after-operations/)

## Problem

In one operation, add `value` to an element or subtract it. Any number of operations is allowed. Return the largest possible smallest missing non-negative integer.

**Example**
```
[1,-10,7,13,6,8], value = 5 → 4
[1,-10,7,13,6,8], value = 7 → 2
```

**Constraints**
* `1 <= nums.length, value <= 10^5`

## Approach: Search an element for each number

> For 0, 1, 2, …, look for an unused element that can become this number.

**Greedy without counting.** It does not matter which element of the same remainder is used.

* Time: **O(n²)** — a search per produced number.
* Space: **O(n)** — the marks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2598/v1/MaximumMex.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2598/v1/MaximumMexTest.java` | JUnit 6 tests |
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

* [v2-count-the-remainders](../v2-count-the-remainders/README.md): Count the remainders (`O(n + value)` time, `O(value)` space)
