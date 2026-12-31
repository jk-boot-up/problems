# 79. Word Search — v1: Extend all paths at the same time

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/word-search/)

## Problem

Given an `m × n` grid of letters and a `word`, return `true` if the word can be traced through **adjacent** cells (horizontally or
vertically), using each cell at most once.

**Example**
```
Input:  board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
        word = "ABCCED" → true,  "SEE" → true,  "ABCB" → false
```

**Constraints**
* `1 <= m, n <= 6`; `1 <= word.length <= 15`

## Approach: Extend all paths at the same time

> Keep every path that spells the first letters, and lengthen all of them by one letter.

**Level by level.** The board has at most 36 cells, so the visited cells of a path fit into the bits of a `long`. Begin with one path for each cell that holds the first letter. For every further letter, continue each path to all fitting unvisited neighbours. If paths are left at the end, the word exists. In contrast to backtracking, all partial paths are stored.

* Time: **O(m · n · 3^L)** — `L` is the length of the word.
* Space: **O(m · n · 3^L)** — all paths of one length.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0079/v1/WordSearch.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0079/v1/WordSearchTest.java` | JUnit 6 tests |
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

* [v2-dfs-backtracking](../v2-dfs-backtracking/README.md): DFS backtracking (`O(m·n·3^L)` time, `O(L)` space)
