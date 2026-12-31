# 877. Stone Game — v1: Best difference per interval

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/stone-game/)

## Problem

An even number of piles stands in a row, with an odd total of stones. Alice and Bob take turns, Alice first; each takes the whole first or last pile. Whoever has more stones wins. Return whether Alice wins if both play as well as possible.

**Example**
```
[5,3,4,5] → true
[3,7,2,3] → true
```

**Constraints**
* `2 <= piles.length <= 500`

## Approach: Best difference per interval

> Compute how many stones the player to move can be ahead at the end.

**Game DP.** `lead[i][j]` is the best difference for the player who moves with the piles `i … j` left. After taking one end, the opponent has the lead of the rest, so subtract it. This also works for variants of the game without the trick, for example with an odd number of piles.

* Time: **O(n²)** — two choices per interval.
* Space: **O(n²)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0877/v1/StoneGame.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0877/v1/StoneGameTest.java` | JUnit 6 tests |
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

* [v2-the-first-player-chooses-the-color](../v2-the-first-player-chooses-the-color/README.md): The first player chooses the color (`O(1)` time, `O(1)` space)
