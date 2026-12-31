# 2594. Minimum Time to Repair Cars — v2: Search the time

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-time-to-repair-cars/)

## Problem

A mechanic of rank `r` repairs `n` cars in `r · n²` minutes. All work at the same time. Return the shortest time to repair `cars` cars.

**Example**
```
ranks = [4,2,3,1], cars = 10 → 16
ranks = [5,1,8], cars = 6    → 16
```

**Constraints**
* `1 <= ranks.length <= 10^5`, `1 <= ranks[i] <= 100`, `1 <= cars <= 10^6`

## Approach: Search the time

> In a given time, a mechanic of rank r repairs the square root of time / r cars.

**Binary search on the answer.** For a time `t`, add `⌊√(t / r)⌋` over all mechanics. More time never means fewer cars. The first mechanic alone needs `r · cars²` minutes, which is an upper bound.

* Time: **O(m log(r · c²))** — `m` mechanics, `c` cars; at most 47 rounds.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2594/v2/RepairCars.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2594/v2/RepairCarsTest.java` | JUnit 6 tests |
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

* [v1-assign-one-car-after-another](../v1-assign-one-car-after-another/README.md): Assign one car after another (`O(c log m)` time, `O(m)` space)
