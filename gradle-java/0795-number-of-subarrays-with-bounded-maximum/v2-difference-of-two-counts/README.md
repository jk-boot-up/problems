# 795. Number of Subarrays with Bounded Maximum — v2: Difference of two counts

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

## Approach: Difference of two counts

> Count the subarrays with a maximum of at most right, and subtract those below left.

**Simpler question.** The number of subarrays with all numbers up to a limit is easy: at each end, add the length of the current run of allowed numbers. The answer is `atMost(right) - atMost(left - 1)`.

* Time: **O(n)** — two passes.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0795/v2/BoundedMaximum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0795/v2/BoundedMaximumTest.java` | JUnit 6 tests |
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

* [v1-all-subarrays](../v1-all-subarrays/README.md): All subarrays (`O(n²)` time, `O(1)` space)
* [v3-two-positions-decide](../v3-two-positions-decide/README.md): Two positions decide (`O(n)` time, `O(1)` space)
