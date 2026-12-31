# 1041. Robot Bounded In Circle — v2: One round is enough

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Simulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/robot-bounded-in-circle/)

## Problem

A robot starts at `(0, 0)` facing north. `G` moves one step, `L` and `R` turn by 90°. It repeats the `instructions` forever. Return whether it always stays within some circle.

**Example**
```
"GGLLGG" → true
"GG"     → false
"GL"     → true
```

**Constraints**
* `1 <= instructions.length <= 100`

## Approach: One round is enough

> After one round the robot stays bounded if it is back at the start or no longer faces north.

**Direction decides.** If the robot is at the origin after one round, it repeats the same path. If it faces another direction, the shift of each round is turned as well, and after two or four rounds the shifts cancel. Only if it still faces north and has moved does it drift away.

* Time: **O(n)** — one round.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1041/v2/RobotBoundedInCircle.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1041/v2/RobotBoundedInCircleTest.java` | JUnit 6 tests |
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

* [v1-walk-four-rounds](../v1-walk-four-rounds/README.md): Walk four rounds (`O(n)` time, `O(1)` space)
