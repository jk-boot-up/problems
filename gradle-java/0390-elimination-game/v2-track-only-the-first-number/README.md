# 390. Elimination Game — v2: Track only the first number

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/elimination-game/)

## Problem

From the list `1 … n`, remove the first number and every second one after it, from left to right. Then do the same from right to left, and so on, until one number is left. Return it.

**Example**
```
n = 9 → 6
n = 1 → 1
```

**Constraints**
* `1 <= n <= 10^9`

## Approach: Track only the first number

> After each round, the rest is described by its first number, the step and the count.

**Arithmetic sequence.** The remaining numbers always have equal distances. The first number changes if the round starts on the left, or if it starts on the right and the count is odd (then the first one is hit too). In these cases, it moves by one step. After each round, the step doubles and the count is halved.

* Time: **O(log n)** — half of the numbers disappear in each round.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0390/v2/EliminationGame.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0390/v2/EliminationGameTest.java` | JUnit 6 tests |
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

* [v1-remove-them-really](../v1-remove-them-really/README.md): Remove them really (`O(n)` time, `O(n)` space)
