# 1155. Number of Dice Rolls With Target Sum — v1: Recursion with memory

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-dice-rolls-with-target-sum/)

## Problem

Roll `n` dice with `k` faces each (`1..k`). Return the number of ordered outcomes whose faces sum to `target`, modulo `10^9 + 7`.

**Example**
```
n = 1, k = 6, target = 3   → 1
n = 2, k = 6, target = 7   → 6
n = 30, k = 30, target = 500 → 222616187
```

**Constraints**
* `1 <= n, k <= 30`, `1 <= target <= 1000`

## Approach: Recursion with memory

> Choose the first die and solve the rest with one die less.

**Top-down.** The number of ways depends only on the number of dice and the missing sum. Without the memory, there would be `kⁿ` ways to follow. A value of `null` means "not computed yet", because 0 is a possible result.

* Time: **O(n · target · k)** — `k` faces for each pair of dice and sum.
* Space: **O(n · target)** — the memory.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1155/v1/DiceRollsTargetSum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1155/v1/DiceRollsTargetSumTest.java` | JUnit 6 tests |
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

* [v2-dp-over-dice-and-sums](../v2-dp-over-dice-and-sums/README.md): DP over dice and sums (`O(n · target · k)` time, `O(target)` space)
