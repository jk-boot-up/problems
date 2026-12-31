# 2751. Robot Collisions — v1: Resolve neighbours again and again

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/robot-collisions/)

## Problem

Robots stand at different positions with a health value and a direction `L` or `R`; all move at the same speed. When two meet, the weaker one is removed and the other loses 1 health; equally strong ones are both removed. Return the health of the survivors in the original order.

**Example**
```
positions = [3,5,2,6], healths = [10,10,15,12], directions = "RLRL"  → [14]
positions = [1,2,5,6], healths = [10,10,11,11], directions = "RLRL" → []
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Resolve neighbours again and again

> Search the line for a robot moving right next to one moving left and let them fight.

**Simulation without a stack.** The order in which independent pairs fight does not change the result. After each fight, start searching from the beginning.

* Time: **O(n²)** — up to `n` fights with a search each.
* Space: **O(n)** — the list of robots.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2751/v1/RobotCollisions.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2751/v1/RobotCollisionsTest.java` | JUnit 6 tests |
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

* [v2-stack-of-robots-moving-right](../v2-stack-of-robots-moving-right/README.md): Stack of robots moving right (`O(n log n)` time, `O(n)` space)
