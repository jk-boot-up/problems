# 2141. Maximum Running Time of N Computers — v2: Set aside batteries that are too large

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-running-time-of-n-computers/)

## Problem

`n` computers must run at the same time. Each needs one battery at any moment, and batteries can be swapped at whole minutes. `batteries[i]` lasts so many minutes in total. Return how many minutes all computers can run.

**Example**
```
n = 2, [3,3,3]   → 4
n = 2, [1,1,1,1] → 2
```

**Constraints**
* `1 <= n <= batteries.length <= 10^5`

## Approach: Set aside batteries that are too large

> A battery above the average can serve one computer all the time; the rest share evenly.

**Compare with the average.** The time cannot exceed `sum / n`. If the largest battery lasts longer than this, it cannot be used up: give it to one computer for good, and solve the rest with `n - 1` computers. Once the largest is not above the average, the energy can be divided completely.

* Time: **O(n log n)** — sorting.
* Space: **O(1)** — besides sorting.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2141/v2/MaxRunningTime.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2141/v2/MaxRunningTimeTest.java` | JUnit 6 tests |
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

* [v1-binary-search-on-the-time](../v1-binary-search-on-the-time/README.md): Binary search on the time (`O(n log V)` time, `O(1)` space)
