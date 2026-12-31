# 2591. Distribute Money to Maximum Children — v1: Try every number of eights

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/distribute-money-to-maximum-children/)

## Problem

Distribute all the money so that every child gets at least 1 dollar and nobody gets exactly 4. Return the largest possible number of children with exactly 8 dollars, or -1 if it is impossible.

**Example**
```
money = 20, children = 3 → 1   (8, 9, 3)
money = 16, children = 2 → 2
```

**Constraints**
* `1 <= money <= 200`, `2 <= children <= 30`

## Approach: Try every number of eights

> Go down from all children and take the first number that leaves a valid rest.

**Check the rest.** With `e` children at 8, the others need at least 1 dollar each. The rest is impossible if nobody is left to take it, or if a single child would get 4.

* Time: **O(c)** — one check per possible number.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2591/v1/DistributeMoney.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2591/v1/DistributeMoneyTest.java` | JUnit 6 tests |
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

* [v2-give-one-dollar-then-sevens](../v2-give-one-dollar-then-sevens/README.md): Give one dollar, then sevens (`O(1)` time, `O(1)` space)
