# 2768. Number of Black Blocks — v1: Look at every block

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-black-blocks/)

## Problem

Some cells of an `m x n` grid are black. A block is a 2 × 2 square. Return an array of size 5 whose entry `i` is the number of blocks with exactly `i` black cells.

**Example**
```
m = 3, n = 3, [[0,0]]             → [3,1,0,0,0]
m = 3, n = 3, [[0,0],[1,1],[0,2]] → [0,2,2,0,0]
```

**Constraints**
* `2 <= m, n <= 10^5`, up to `10^4` black cells

## Approach: Look at every block

> Visit all top-left corners and count black cells in the square.

**Direct count.** Put the black cells in a set, then test the four cells of each of the `(m - 1)(n - 1)` blocks. Only suitable for small grids.

* Time: **O(m · n)** — every block.
* Space: **O(c)** — the set of black cells.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2768/v1/CountBlackBlocks.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2768/v1/CountBlackBlocksTest.java` | JUnit 6 tests |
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

* [v2-count-only-touched-blocks](../v2-count-only-touched-blocks/README.md): Count only touched blocks (`O(c)` time, `O(c)` space)
