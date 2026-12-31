# 1052. Grumpy Bookstore Owner — v1: Try every window

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/grumpy-bookstore-owner/)

## Problem

In minute `i`, `customers[i]` people visit. They are unsatisfied if `grumpy[i] == 1`. Once, the owner can stay calm for `minutes` consecutive minutes. Return the largest number of satisfied customers.

**Example**
```
customers = [1,0,1,2,1,1,7,5], grumpy = [0,1,0,1,0,1,0,1], minutes = 3 → 16
customers = [1], grumpy = [0], minutes = 1                             → 1
```

**Constraints**
* `1 <= minutes <= n <= 2 * 10^4`

## Approach: Try every window

> Count the satisfied customers for every start of the calm period.

**Brute force.** For each start, a customer counts if the minute is calm or lies in the window.

* Time: **O(n²)** — `n` starts, `n` minutes each.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1052/v1/GrumpyBookstoreOwner.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1052/v1/GrumpyBookstoreOwnerTest.java` | JUnit 6 tests |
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

* [v2-slide-over-the-lost-customers](../v2-slide-over-the-lost-customers/README.md): Slide over the lost customers (`O(n)` time, `O(1)` space)
