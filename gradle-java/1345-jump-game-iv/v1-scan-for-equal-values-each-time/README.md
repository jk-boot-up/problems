# 1345. Jump Game IV — v1: Scan for equal values each time

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/jump-game-iv/)

## Problem

From index `i` you may go to `i + 1`, `i - 1`, or any `j` with `arr[j] == arr[i]`. Return the smallest number of steps from the first to the last index.

**Example**
```
[100,-23,-23,404,100,23,23,23,3,404] → 3
[7]                                  → 0
[7,6,9,6,9,6,9,7]                    → 1
```

**Constraints**
* `1 <= arr.length <= 5 * 10^4`

## Approach: Scan for equal values each time

> Look through the whole array for every index taken from the queue.

**Without preparation.** The same search, but the equal values are looked for again and again. With many equal numbers this becomes slow.

* Time: **O(n²)** — a scan per index.
* Space: **O(n)** — steps and queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1345/v1/JumpToEqualValues.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1345/v1/JumpToEqualValuesTest.java` | JUnit 6 tests |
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

* [v2-bfs-that-uses-each-value-once](../v2-bfs-that-uses-each-value-once/README.md): BFS that uses each value once (`O(n)` time, `O(n)` space)
