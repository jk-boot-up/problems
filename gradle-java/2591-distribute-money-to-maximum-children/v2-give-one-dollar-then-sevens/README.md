# 2591. Distribute Money to Maximum Children — v2: Give one dollar, then sevens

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

## Approach: Give one dollar, then sevens

> After one dollar for everybody, a child needs seven more to have exactly eight.

**Two special cases.** Give everybody 1 dollar; then `rest / 7` children can be raised to 8. If all children have 8 but money is left, one of them must take it. If a single child is left with 1 + 3 = 4 dollars, another child must help out. In both cases the answer is one less.

* Time: **O(1)** — a few calculations.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2591/v2/DistributeMoney.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2591/v2/DistributeMoneyTest.java` | JUnit 6 tests |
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

* [v1-try-every-number-of-eights](../v1-try-every-number-of-eights/README.md): Try every number of eights (`O(c)` time, `O(1)` space)
