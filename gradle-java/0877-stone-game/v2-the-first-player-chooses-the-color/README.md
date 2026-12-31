# 877. Stone Game — v2: The first player chooses the color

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

## Approach: The first player chooses the color

> Alice can take all piles with an even index or all with an odd index, whichever is worth more.

**Strategy argument.** At Alice's turn, the two ends always have different parity: one even and one odd index. If she takes an even one, only odd ones are at both ends for Bob, and vice versa. So she can force either all even or all odd piles. The total is odd, so one of the two groups is larger.

* Time: **O(1)** — the answer is always true.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0877/v2/StoneGame.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0877/v2/StoneGameTest.java` | JUnit 6 tests |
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

* [v1-best-difference-per-interval](../v1-best-difference-per-interval/README.md): Best difference per interval (`O(n²)` time, `O(n²)` space)
