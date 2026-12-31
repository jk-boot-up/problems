# 1041. Robot Bounded In Circle — v1: Walk four rounds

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

## Approach: Walk four rounds

> After at most four rounds the robot faces north again; then it must be at the start.

**Simulate.** One round turns the robot by a multiple of 90°, so four rounds always restore the direction. The robot is bounded exactly if it is then back at the origin.

* Time: **O(n)** — four rounds.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1041/v1/RobotBoundedInCircle.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1041/v1/RobotBoundedInCircleTest.java` | JUnit 6 tests |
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

* [v2-one-round-is-enough](../v2-one-round-is-enough/README.md): One round is enough (`O(n)` time, `O(1)` space)
