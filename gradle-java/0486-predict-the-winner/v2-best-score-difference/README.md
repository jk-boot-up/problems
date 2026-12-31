# 486. Predict the Winner — v2: Best score difference

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/predict-the-winner/)

## Problem

Two players take turns taking a number from either end of `nums` and adding it to their score; both play as well as possible. Return whether player 1 wins or ties.

**Example**
```
[1,5,2]     → false
[1,5,233,7] → true
```

**Constraints**
* `1 <= nums.length <= 20`

## Approach: Best score difference

> Store by how much the player to move can beat the other one on each interval.

**One number instead of two scores.** `lead[i][j]` is the best lead of the player to move on `nums[i..j]`. After taking `nums[i]`, the opponent has the lead `lead[i + 1][j]`, so the result is `nums[i] - lead[i + 1][j]`; the same goes for the right end. A single row is enough when `i` goes downwards.

* Time: **O(n²)** — every interval once.
* Space: **O(n)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0486/v2/PredictTheWinner.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0486/v2/PredictTheWinnerTest.java` | JUnit 6 tests |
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

* [v1-play-out-all-games](../v1-play-out-all-games/README.md): Play out all games (`O(2^n)` time, `O(n)` space)
