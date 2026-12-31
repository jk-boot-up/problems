# 3471. Find the Largest Almost Missing Integer — v2: Only the ends matter

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-largest-almost-missing-integer/)

## Problem

A number is almost missing if it occurs in exactly one subarray of length `k`. Return the largest almost missing number, or `-1`.

**Example**
```
[3,9,2,1,7], k = 3   → 7
[3,9,7,2,1,7], k = 4 → 3
[0,0], k = 1         → -1
```

**Constraints**
* `1 <= k <= n <= 50`, values from `0` to `50`

## Approach: Only the ends matter

> A number inside the array belongs to several windows, so only the first and last one can be the answer.

**Three cases.** For `k == n`, there is only one window: take the maximum. For `k == 1`, every number that occurs once counts. Otherwise, each inner index lies in at least two windows; only the first and the last number can be in exactly one, and only if they do not occur again.

* Time: **O(n)** — count once, look once.
* Space: **O(1)** — 51 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3471/v2/AlmostMissing.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3471/v2/AlmostMissingTest.java` | JUnit 6 tests |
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

* [v1-look-at-every-window](../v1-look-at-every-window/README.md): Look at every window (`O(n · k)` time, `O(1)` space)
