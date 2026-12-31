# 292. Nim Game — v1: Winning positions step by step

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/nim-game/)

## Problem

There is a heap of `n` stones. Players alternate removing 1, 2 or 3 stones; whoever takes the last stone wins. You move first and both
players play optimally. Return `true` if you can win.

**Example**
```
n = 4 → false
n = 1 → true
n = 5 → true
```

**Constraints**
* `1 <= n <= 2^31 - 1`

## Approach: Winning positions step by step

> A position wins if one of the three moves leads to a losing position.

**Game theory by DP.** With 0 stones left, the player to move has lost. The two positions before that do not exist; they count as won, so that nobody wants to leave them. Compute all positions from small to large. Only the last three positions matter, so three variables are enough. The results show a pattern: every fourth position loses, which leads to the direct formula.

* Time: **O(n)** — one step per position.
* Space: **O(1)** — the last three positions.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0292/v1/NimGame.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0292/v1/NimGameTest.java` | JUnit 6 tests |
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

* [v2-multiples-of-four-lose](../v2-multiples-of-four-lose/README.md): Multiples of four lose (`O(1)` time, `O(1)` space)
