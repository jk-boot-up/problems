# 1275. Find Winner on a Tic Tac Toe Game — v1: Play and check all lines

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-winner-on-a-tic-tac-toe-game/)

## Problem

`moves` lists the moves of a tic-tac-toe game, starting with A. Return `"A"` or `"B"` if that player has won, `"Draw"` if the board is full, and `"Pending"` otherwise.

**Example**
```
[[0,0],[2,0],[1,1],[2,1],[2,2]]       → "A"
[[0,0],[1,1],[0,1],[0,2],[1,0],[2,0]] → "B"
```

**Constraints**
* `1 <= moves.length <= 9`, moves are valid

## Approach: Play and check all lines

> Fill the board, then test the eight lines.

**Finished board.** The moves are valid, so at most one player has a full line. Fill in all marks and compare the three cells of each line.

* Time: **O(m)** — the moves and eight lines.
* Space: **O(1)** — the board.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1275/v1/TicTacToeWinner.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1275/v1/TicTacToeWinnerTest.java` | JUnit 6 tests |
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

* [v2-count-marks-per-line](../v2-count-marks-per-line/README.md): Count marks per line (`O(m)` time, `O(1)` space)
