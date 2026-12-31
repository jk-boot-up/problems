# 773. Sliding Puzzle — v2: BFS over boards as text

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sliding-puzzle/)

## Problem

On a 2 × 3 board with the tiles 1 to 5 and the empty square 0, one move swaps 0 with a neighbour. Return the fewest moves to reach `[[1,2,3],[4,5,0]]`, or -1.

**Example**
```
[[1,2,3],[4,0,5]] → 1
[[1,2,3],[5,4,0]] → -1
[[4,1,2],[5,0,3]] → 5
```

**Constraints**
* a permutation of `0 … 5`

## Approach: BFS over boards as text

> Every board is a node; a move of the empty square leads to a neighbour.

**Shortest path.** Write the board as a string of six characters. The neighbours of each index are fixed. Breadth-first search visits the boards in the order of their distance. There are only `6! = 720` boards, and half of them can never be solved.

* Time: **O((m · n)!)** — all boards in the worst case; 720 here.
* Space: **O((m · n)!)** — the visited boards.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0773/v2/SlidingPuzzle.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0773/v2/SlidingPuzzleTest.java` | JUnit 6 tests |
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

* [v1-iterative-deepening-with-a-lower-bound](../v1-iterative-deepening-with-a-lower-bound/README.md): Iterative deepening with a lower bound (`O(b^d)` time, `O(d)` space)
