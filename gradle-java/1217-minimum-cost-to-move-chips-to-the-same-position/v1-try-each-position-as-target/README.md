# 1217. Minimum Cost to Move Chips to The Same Position — v1: Try each position as target

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-move-chips-to-the-same-position/)

## Problem

Moving a chip by 2 costs 0, moving it by 1 costs 1. Return the lowest cost to bring all chips to one position.

**Example**
```
[1,2,3]        → 1
[2,2,2,3,3]    → 2
[1,1000000000] → 1
```

**Constraints**
* `1 <= position.length <= 100`, positions up to `10^9`

## Approach: Try each position as target

> Compute the cost of moving all chips to the place of each chip.

**Direct from the rules.** An odd distance costs 1, an even one nothing. The target can always be the position of some chip.

* Time: **O(n²)** — `n` targets, `n` chips each.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1217/v1/MoveChips.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1217/v1/MoveChipsTest.java` | JUnit 6 tests |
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

* [v2-count-odd-and-even](../v2-count-odd-and-even/README.md): Count odd and even (`O(n)` time, `O(1)` space)
