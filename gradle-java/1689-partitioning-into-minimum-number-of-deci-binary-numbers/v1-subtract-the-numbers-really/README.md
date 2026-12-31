# 1689. Partitioning Into Minimum Number Of Deci-Binary Numbers — v1: Subtract the numbers really

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/partitioning-into-minimum-number-of-deci-binary-numbers/)

## Problem

A deci-binary number has only the digits 0 and 1 and no leading zeros. Return the smallest count of such numbers with the sum `n` (given as text).

**Example**
```
"32"    → 3   (10 + 11 + 11)
"82734" → 8
```

**Constraints**
* up to `10^5` digits

## Approach: Subtract the numbers really

> Take away one deci-binary number after the other until 0 is left.

**Simulation.** In each round, subtract 1 from every digit that is not 0. This is the largest deci-binary number that fits below the rest.

* Time: **O(n)** — at most nine rounds over all digits.
* Space: **O(n)** — the digits.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1689/v1/DeciBinaryPartition.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1689/v1/DeciBinaryPartitionTest.java` | JUnit 6 tests |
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

* [v2-largest-digit](../v2-largest-digit/README.md): Largest digit (`O(n)` time, `O(1)` space)
