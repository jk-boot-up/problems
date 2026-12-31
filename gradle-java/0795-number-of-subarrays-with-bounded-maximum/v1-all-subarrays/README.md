# 795. Number of Subarrays with Bounded Maximum — v1: All subarrays

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-subarrays-with-bounded-maximum/)

## Problem

Return the number of non-empty subarrays whose maximum lies in `[left, right]`.

**Example**
```
[2,1,4,3], left = 2, right = 3   → 3
[2,9,2,5,6], left = 2, right = 8 → 7
```

**Constraints**
* up to `10^5` numbers up to `10^9`

## Approach: All subarrays

> Extend from each start and keep the maximum.

**Brute force.** Stop as soon as the maximum is above `right`.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0795/v1/BoundedMaximum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0795/v1/BoundedMaximumTest.java` | JUnit 6 tests |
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

* [v2-difference-of-two-counts](../v2-difference-of-two-counts/README.md): Difference of two counts (`O(n)` time, `O(1)` space)
* [v3-two-positions-decide](../v3-two-positions-decide/README.md): Two positions decide (`O(n)` time, `O(1)` space)
