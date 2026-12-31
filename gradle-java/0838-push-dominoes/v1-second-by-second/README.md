# 838. Push Dominoes — v1: Second by second

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/push-dominoes/)

## Problem

`L` and `R` are dominoes pushed to the left or right at the same time, `.` stands upright. Falling dominoes push their neighbours second by second; if one is hit from both sides at once, it stays upright. Return the final state.

**Example**
```
"RR.L"           → "RR.L"
".L.R...LR..L.." → "LL.RR.LLRRLL.."
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Second by second

> Simulate the falling until nothing changes.

**Simulation.** In each second, an upright domino falls if exactly one neighbour that is falling pushes it. All changes happen at once, so read from the old state and write to a new one.

* Time: **O(n²)** — up to `n` seconds.
* Space: **O(n)** — two states.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0838/v1/PushDominoes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0838/v1/PushDominoesTest.java` | JUnit 6 tests |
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

* [v2-fill-between-two-pushes](../v2-fill-between-two-pushes/README.md): Fill between two pushes (`O(n)` time, `O(n)` space)
