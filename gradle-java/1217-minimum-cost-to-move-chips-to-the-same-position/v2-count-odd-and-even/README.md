# 1217. Minimum Cost to Move Chips to The Same Position — v2: Count odd and even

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

## Approach: Count odd and even

> Moves by 2 are free, so only the parity of a position matters.

**Two piles.** All chips on even positions can gather for free, and so can the odd ones. Then the smaller pile moves by 1.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1217/v2/MoveChips.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1217/v2/MoveChipsTest.java` | JUnit 6 tests |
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

* [v1-try-each-position-as-target](../v1-try-each-position-as-target/README.md): Try each position as target (`O(n²)` time, `O(1)` space)
