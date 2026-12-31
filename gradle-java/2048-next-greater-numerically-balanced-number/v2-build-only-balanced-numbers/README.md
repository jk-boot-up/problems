# 2048. Next Greater Numerically Balanced Number — v2: Build only balanced numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/next-greater-numerically-balanced-number/)

## Problem

A number is balanced if every digit `d` in it occurs exactly `d` times. Return the smallest balanced number greater than `n`.

**Example**
```
1    → 22
1000 → 1333
3000 → 3133
```

**Constraints**
* `0 <= n <= 10^6`

## Approach: Build only balanced numbers

> Choose digits from left to right and give up when the missing copies do not fit any more.

**Search with pruning.** For each length, beginning with that of `n`, try the digits in rising order. Every digit used needs a certain number of further copies; if they exceed the free places, stop. The numbers arise in rising order, so the first one above `n` is the answer.

* Time: **O(1)** — for up to 7 digits there are only a few hundred balanced numbers.
* Space: **O(1)** — ten counters and at most 7 levels.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2048/v2/BalancedNumber.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2048/v2/BalancedNumberTest.java` | JUnit 6 tests |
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

* [v1-test-number-after-number](../v1-test-number-after-number/README.md): Test number after number (`O(g · log n)` time, `O(log n)` space)
