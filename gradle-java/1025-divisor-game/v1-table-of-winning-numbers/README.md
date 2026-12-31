# 1025. Divisor Game — v1: Table of winning numbers

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/divisor-game/)

## Problem

A number `n` is on the board. The player whose turn it is chooses `x` with `0 < x < n` that divides `n` and replaces `n` by `n - x`. Whoever cannot move loses. Alice begins; both play perfectly. Return whether she wins.

**Example**
```
2 → true
3 → false
```

**Constraints**
* `1 <= n <= 1000`

## Approach: Table of winning numbers

> A number is won if some move leads to a lost one.

**Game DP.** Compute from small to large: `wins[m]` is true if a divisor `x` exists with `wins[m - x]` false. The table makes the pattern of even and odd visible.

* Time: **O(n²)** — all candidates `x` for every number.
* Space: **O(n)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1025/v1/DivisorGame.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1025/v1/DivisorGameTest.java` | JUnit 6 tests |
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

* [v2-even-numbers-win](../v2-even-numbers-win/README.md): Even numbers win (`O(1)` time, `O(1)` space)
