# 1603. Design Parking System — v2: One counter per size

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-parking-system/)

## Problem

A parking lot has `big`, `medium` and `small` places. `addCar(type)` (1 big, 2 medium, 3 small) parks a car in a place of its own size and returns true, or returns false if none is free.

**Example**
```
ParkingSystem(1, 1, 0): addCar(1) → true, addCar(2) → true, addCar(3) → false, addCar(1) → false
```

**Constraints**
* `0 <= places <= 1000`, up to `1000` calls

## Approach: One counter per size

> Store the free places in an array indexed by the car type.

**Count down.** The car type is the index into an array of free places. If the counter is positive, lower it and return true.

* Time: **O(1)** — per call.
* Space: **O(1)** — three counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1603/v2/ParkingSystem.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1603/v2/ParkingSystemTest.java` | JUnit 6 tests |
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

* [v1-keep-the-parked-cars](../v1-keep-the-parked-cars/README.md): Keep the parked cars (`O(n)` time, `O(n)` space)
