# 909. Snakes and Ladders — v1: Update until nothing changes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/snakes-and-ladders/)

## Problem

An `n × n` board is numbered `1..n²` in a **boustrophedon** pattern starting at the bottom-left (row direction alternates). From
square `cur`, a die roll moves you to any of `cur+1 .. min(cur+6, n²)`. If that square has `board[r][c] != -1`, you must take the
snake or ladder to that square (only one per move). Return the fewest rolls to reach `n²`, or `-1`.

**Example**
```
Input:  board = [[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],[-1,-1,-1,-1,-1,-1],
                 [-1,35,-1,-1,13,-1],[-1,-1,-1,-1,-1,-1],[-1,15,-1,-1,-1,-1]]
Output: 4
```

**Constraints**
* `2 <= n <= 20`; squares 1 and n² have no snake or ladder.

## Approach: Update until nothing changes

> Improve the number of throws for every square in repeated rounds.

**Relaxation (Bellman–Ford).** All squares begin with an unknown distance, only square 1 with 0. In each round, every known square improves the six targets behind it. When a round changes nothing, all distances are final. A breadth-first search needs to look at each square only once.

* Time: **O(n² · r)** — `r` rounds over all squares; `r` is at most the largest number of throws plus one.
* Space: **O(n²)** — one distance per square.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0909/v1/SnakesAndLadders.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0909/v1/SnakesAndLaddersTest.java` | JUnit 6 tests |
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

* [v2-bfs-over-squares](../v2-bfs-over-squares/README.md): BFS over squares (`O(n²)` time, `O(n²)` space)
