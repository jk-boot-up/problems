# 529. Minesweeper — v1: BFS with a queue

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minesweeper/)

## Problem

`M` is a hidden mine, `E` a hidden empty cell. Clicking a mine turns it into `X`. Clicking an empty cell shows the number of mines around it (`1`–`8`), or `B` if there are none; in that case all hidden neighbours are revealed in the same way. Return the board after one click.

**Example**
```
EEEEE         B1E1B
EEMEE  click  B1M1B
EEEEE  (3,0)  B111B
EEEEE   →     BBBBB
```

**Constraints**
* `1 <= m, n <= 50`

## Approach: BFS with a queue

> Reveal in rings around the click, without recursion.

**Queue instead of recursion.** Mark neighbours as `B` when they are queued so that none is added twice. When a cell is taken out, count its mines: with mines it becomes a digit, without mines its hidden neighbours are queued.

* Time: **O(m · n)** — each cell once.
* Space: **O(m · n)** — the queue in the worst case.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0529/v1/Minesweeper.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0529/v1/MinesweeperTest.java` | JUnit 6 tests |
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

* [v2-dfs-from-the-click](../v2-dfs-from-the-click/README.md): DFS from the click (`O(m · n)` time, `O(m · n)` space)
