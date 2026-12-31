# 1963. Minimum Number of Swaps to Make the String Balanced — v1: Perform the swaps

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-swaps-to-make-the-string-balanced/)

## Problem

`s` has as many `[` as `]`. You may swap any two characters. Return the minimum number of swaps to make it balanced.

**Example**
```
"][]["   → 1
"]]][[[" → 2
"[]"     → 0
```

**Constraints**
* `2 <= n <= 10^6`

## Approach: Perform the swaps

> Whenever the balance falls below zero, swap that bracket with the last opening one.

**Two pointers.** Scan with a balance. If a `]` makes it negative, search from the right for the last `[` and swap. The right pointer only moves left.

* Time: **O(n)** — both pointers together pass the string once.
* Space: **O(n)** — an array of characters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1963/v1/MinSwapsBalanced.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1963/v1/MinSwapsBalancedTest.java` | JUnit 6 tests |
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

* [v2-count-unmatched-brackets](../v2-count-unmatched-brackets/README.md): Count unmatched brackets (`O(n)` time, `O(1)` space)
