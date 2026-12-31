# 464. Can I Win — v2: Memory per set of used numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/can-i-win/)

## Problem

Two players take turns choosing a number from `1` to `maxChoosableInteger`; each number can be used only once. Whoever first brings the sum to `desiredTotal` or more wins. Return whether the first player can force a win.

**Example**
```
10, 11 → false
10, 0  → true
10, 1  → true
```

**Constraints**
* `1 <= maxChoosableInteger <= 20`, `0 <= desiredTotal <= 300`

## Approach: Memory per set of used numbers

> The set of used numbers determines the total, so it is the complete state of the game.

**Win and loss positions.** A position is won if some free number reaches the total at once or leads to a lost position for the opponent. Sets of used numbers are bitmasks; each result is stored. If even the sum of all numbers is too small, nobody wins.

* Time: **O(n · 2^n)** — `n` choices for each set.
* Space: **O(2^n)** — one result per set.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0464/v2/CanIWin.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0464/v2/CanIWinTest.java` | JUnit 6 tests |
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

* [v1-plain-game-search](../v1-plain-game-search/README.md): Plain game search (`O(n!)` time, `O(n)` space)
