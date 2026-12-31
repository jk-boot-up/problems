# 488. Zuma Game — v2: Breadth-first search with pruning

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/zuma-game/)

## Problem

Insert balls from `hand` anywhere into the row `board`. Groups of three or more equal neighbours vanish, and this can go on in a chain. Return the fewest balls needed to clear the board, or -1.

**Example**
```
board = "WRRBBW", hand = "RB"      → -1
board = "WWRRBBWW", hand = "WRBRW" → 2
board = "G", hand = "GGGGG"        → 2
```

**Constraints**
* up to `16` balls on the board and `5` in the hand

## Approach: Breadth-first search with pruning

> Try useful insertions only: next to a ball of the same colour, or between two equal balls.

**States and useful moves.** A state is the board plus the sorted hand; a breadth-first search finds the fewest moves. Inserting a ball matters only in front of an equal one, or as a separator between two equal balls. Everything else can be postponed. Visited states are stored in a set.

* Time: **O((n + h)^h · n)** — at most `h` insertions, each at one of about `n + h` places; pruning keeps it far smaller.
* Space: **O(number of states)** — the visited states.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0488/v2/ZumaGame.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0488/v2/ZumaGameTest.java` | JUnit 6 tests |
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

* [v1-depth-first-over-all-insertions](../v1-depth-first-over-all-insertions/README.md): Depth-first over all insertions (`O((n + h)^h · n)` time, `O(number of states)` space)
