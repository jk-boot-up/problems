# 773. Sliding Puzzle — v1: Iterative deepening with a lower bound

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

## Approach: Iterative deepening with a lower bound

> Search in depth with a growing limit and cut branches that cannot make it.

**IDA\*.** Every tile must travel at least its Manhattan distance. A depth-first search with a move limit gives up when the moves so far plus this bound exceed the limit. If it fails, raise the limit. The number of inversions tells in advance whether a board can be solved: for three columns it must be even.

* Time: **O(b^d)** — `d` moves with branching factor `b` below 2; the bound cuts most branches.
* Space: **O(d)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0773/v1/SlidingPuzzle.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0773/v1/SlidingPuzzleTest.java` | JUnit 6 tests |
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

* [v2-bfs-over-boards-as-text](../v2-bfs-over-boards-as-text/README.md): BFS over boards as text (`O((m · n)!)` time, `O((m · n)!)` space)
