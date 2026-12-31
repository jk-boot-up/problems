# 1665. Minimum Initial Energy to Finish Tasks — v2: Largest reserve first

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-initial-energy-to-finish-tasks/)

## Problem

Task `[actual, minimum]` can only be started with at least `minimum` energy and uses `actual` of it. In a freely chosen order, return the smallest initial energy that allows all tasks.

**Example**
```
[[1,2],[2,4],[4,8]]                   → 8
[[1,3],[2,4],[10,11],[10,12],[8,9]]   → 32
```

**Constraints**
* `1 <= tasks.length <= 10^5`, `actual <= minimum <= 10^4`

## Approach: Largest reserve first

> Do the tasks with the largest difference between required and used energy first.

**Sort by `minimum - actual`.** What a task requires but does not use is still there for later tasks, so tasks with a large reserve come early. Swapping two neighbours in the wrong order never raises the need. Then go through the tasks: if the current energy is below the minimum, the initial energy had to be higher by the difference.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1665/v2/MinimumEffort.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1665/v2/MinimumEffortTest.java` | JUnit 6 tests |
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

* [v1-backwards-from-the-last-task](../v1-backwards-from-the-last-task/README.md): Backwards from the last task (`O(n log n)` time, `O(1)` space)
