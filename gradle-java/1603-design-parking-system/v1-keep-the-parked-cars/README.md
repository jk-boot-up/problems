# 1603. Design Parking System — v1: Keep the parked cars

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-parking-system/)

## Problem

A parking lot has `big`, `medium` and `small` places. `addCar(type)` (1 big, 2 medium, 3 small) parks a car in a place of its own size and returns true, or returns false if none is free.

**Example**
```
ParkingSystem(1, 1, 0): addCar(1) → true, addCar(2) → true, addCar(3) → false, addCar(1) → false
```

**Constraints**
* `0 <= places <= 1000`, up to `1000` calls

## Approach: Keep the parked cars

> Store every parked car and count those of the same type each time.

**Recompute the state.** A list holds the parked cars. For each new car, count the cars of its type and compare with the capacity.

* Time: **O(n)** — per call, `n` parked cars.
* Space: **O(n)** — the list.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1603/v1/ParkingSystem.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1603/v1/ParkingSystemTest.java` | JUnit 6 tests |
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

* [v2-one-counter-per-size](../v2-one-counter-per-size/README.md): One counter per size (`O(1)` time, `O(1)` space)
