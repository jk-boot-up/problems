# 1550. Three Consecutive Odds — v2: Count the current run

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/three-consecutive-odds/)

## Problem

Return whether the array contains three consecutive odd numbers.

**Example**
```
[2,6,4,1]                → false
[1,2,34,3,4,5,7,23,12]   → true   (5, 7, 23)
```

**Constraints**
* up to `1000` numbers

## Approach: Count the current run

> An odd number extends the run, an even one ends it.

**One counter.** Stop as soon as the run has length 3.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1550/v2/ThreeOdds.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1550/v2/ThreeOddsTest.java` | JUnit 6 tests |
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

* [v1-test-each-group-of-three](../v1-test-each-group-of-three/README.md): Test each group of three (`O(n)` time, `O(1)` space)
