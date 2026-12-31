# 1436. Destination City — v1: Follow the paths

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/destination-city/)

## Problem

Each entry `[a, b]` is a direct path from city `a` to city `b`; together they form one line without a loop. Return the city where the line ends.

**Example**
```
[["London","New York"],["New York","Lima"],["Lima","Sao Paulo"]] → "Sao Paulo"
```

**Constraints**
* up to `100` paths

## Approach: Follow the paths

> Go from city to city and search the next path each time.

**No extra memory.** Begin with the first target. As long as a path begins there, move on to its target.

* Time: **O(n²)** — one search per step.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1436/v1/DestinationCity.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1436/v1/DestinationCityTest.java` | JUnit 6 tests |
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

* [v2-set-of-start-cities](../v2-set-of-start-cities/README.md): Set of start cities (`O(n)` time, `O(n)` space)
