# 1046. Last Stone Weight — v1: Sort again each time

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/last-stone-weight/)

## Problem

Repeatedly smash the two heaviest stones `x <= y`: if equal, both vanish; otherwise a stone of weight `y - x` remains. Return the weight of
the last stone, or 0 if none remain.

**Example**
```
[2,7,4,1,8,1] → 1
```

**Constraints**
* `1 <= stones.length <= 30`

## Approach: Sort again each time

> Sort the stones, smash the two last ones, and repeat.

**Simulation.** After sorting, the two heaviest stones are at the end. Only one new stone comes in per round, but the list is sorted again.

* Time: **O(n² log n)** — up to `n` rounds with sorting; nearly sorted lists are faster in practice.
* Space: **O(n)** — the list.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1046/v1/LastStoneWeight.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1046/v1/LastStoneWeightTest.java` | JUnit 6 tests |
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

* [v2-max-heap-simulation](../v2-max-heap-simulation/README.md): Max-heap simulation (`O(n log n)` time, `O(n)` space)
