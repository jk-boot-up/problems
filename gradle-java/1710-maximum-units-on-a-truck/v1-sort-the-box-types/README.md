# 1710. Maximum Units on a Truck — v1: Sort the box types

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-units-on-a-truck/)

## Problem

`boxTypes[i] = [count, unitsPerBox]`. A truck holds at most `truckSize` boxes. Return the maximum total units it can carry.

**Example**
```
boxTypes = [[1,3],[2,2],[3,1]], truckSize = 4 → 8
boxTypes = [[5,10],[2,5],[4,7],[3,9]], truckSize = 10 → 91
```

**Constraints**
* `1 <= boxTypes.length <= 1000`, `1 <= count, unitsPerBox <= 1000`, `1 <= truckSize <= 10^6`

## Approach: Sort the box types

> Load the types with the most units first.

**Greedy.** Every box needs the same room, so the units per box decide. Only the last type may be loaded in part.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — sorted in place; the sort needs O(log n) of stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1710/v1/MaximumUnitsOnTruck.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1710/v1/MaximumUnitsOnTruckTest.java` | JUnit 6 tests |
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

* [v2-greedy-by-units-per-box](../v2-greedy-by-units-per-box/README.md): Greedy by units per box (`O(n + U)` time, `O(U)` space)
