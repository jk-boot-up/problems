# 2169. Count Operations to Obtain Zero — v1: Subtract step by step

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-operations-to-obtain-zero/)

## Problem

In each operation, subtract the smaller number from the larger one (`num2` from `num1` if they are equal). Return the number of operations until one of them is 0.

**Example**
```
2, 3   → 3
10, 10 → 1
```

**Constraints**
* `0 <= num1, num2 <= 10^5`

## Approach: Subtract step by step

> Carry out every operation.

**Simulation.** With `num2 = 1`, every step only subtracts 1.

* Time: **O(max(a, b))** — at most this many subtractions.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2169/v1/OperationsToZero.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2169/v1/OperationsToZeroTest.java` | JUnit 6 tests |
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

* [v2-euclid-s-algorithm](../v2-euclid-s-algorithm/README.md): Euclid's algorithm (`O(log min(a, b))` time, `O(1)` space)
