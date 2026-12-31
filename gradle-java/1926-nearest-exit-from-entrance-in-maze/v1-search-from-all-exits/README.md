# 1926. Nearest Exit from Entrance in Maze — v1: Search from all exits

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/nearest-exit-from-entrance-in-maze/)

## Problem

In a maze of `'.'` (empty) and `'+'` (wall), starting at `entrance`, return the number of steps to the nearest **exit**: an empty cell on the
border that is not the entrance. Return `-1` if none is reachable.

**Example**
```
maze = [["+","+",".","+"],[".",".",".","+"],["+","+","+","."]], entrance = [1,2] → 1
maze = [["+","+","+"],[".",".","."],["+","+","+"]], entrance = [1,0]             → 2
```

**Constraints**
* `1 <= m, n <= 100`

## Approach: Search from all exits

> Begin at every exit at the same time and stop at the entrance.

**Multi-source BFS.** All free cells on the border except the entrance have distance 0. The search spreads in rings; when it reaches the entrance, the distance of the nearest exit is known. This direction is useful if there are many questions for the same maze.

* Time: **O(m · n)** — each cell enters the queue at most once.
* Space: **O(m · n)** — distances and queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1926/v1/NearestExit.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1926/v1/NearestExitTest.java` | JUnit 6 tests |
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

* [v2-bfs-from-the-entrance](../v2-bfs-from-the-entrance/README.md): BFS from the entrance (`O(m·n)` time, `O(m·n)` space)
