# 1049. Last Stone Weight II — v1: Try all signs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/last-stone-weight-ii/)

## Problem

Smash two stones: equal ones vanish, otherwise a stone with the difference remains. Return the smallest possible weight of the last stone (0 if none is left).

**Example**
```
[2,7,4,1,8,1]    → 1
[31,26,33,21,40] → 5
```

**Constraints**
* `1 <= stones.length <= 30`, `1 <= stones[i] <= 100`

## Approach: Try all signs

> Put each stone into the first or the second group.

**Recursion over the difference.** For each stone, add it to or subtract it from the difference so far. By symmetry, one can work with absolute values.

* Time: **O(2^n)** — two choices per stone.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1049/v1/LastStoneWeight.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1049/v1/LastStoneWeightTest.java` | JUnit 6 tests |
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

* [v2-subset-sums-up-to-half](../v2-subset-sums-up-to-half/README.md): Subset sums up to half (`O(n · W)` time, `O(W)` space)
