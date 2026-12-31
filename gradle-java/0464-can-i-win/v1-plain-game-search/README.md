# 464. Can I Win — v1: Plain game search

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

## Approach: Plain game search

> The same rules without remembering any position.

**Recursion.** The same set of used numbers appears in many different orders and is solved again every time.

* Time: **O(n!)** — all orders of the numbers in the worst case.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0464/v1/CanIWin.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0464/v1/CanIWinTest.java` | JUnit 6 tests |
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

* [v2-memory-per-set-of-used-numbers](../v2-memory-per-set-of-used-numbers/README.md): Memory per set of used numbers (`O(n · 2^n)` time, `O(2^n)` space)
