# 2594. Minimum Time to Repair Cars — v1: Assign one car after another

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

## Approach: Assign one car after another

> Give each car to the mechanic who would finish it first.

**Heap.** The heap is ordered by the time at which a mechanic would be finished with one more car. Take the top, give the car, and insert the next time `r · (n + 1)²`. The time of the last car is the answer.

* Time: **O(c log m)** — one heap operation per car.
* Space: **O(m)** — the heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2594/v1/RepairCars.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2594/v1/RepairCarsTest.java` | JUnit 6 tests |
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

* [v2-search-the-time](../v2-search-the-time/README.md): Search the time (`O(m log(r · c²))` time, `O(1)` space)
