# 1672. Richest Customer Wealth — v1: Store all totals

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Matrix &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/richest-customer-wealth/)

## Problem

`accounts[i][j]` is the money customer `i` has in bank `j`. Return the wealth (row total) of the richest customer.

**Example**
```
[[1,2,3],[3,2,1]]      → 6
[[1,5],[7,3],[3,5]]    → 10
```

**Constraints**
* `1 <= m, n <= 50`

## Approach: Store all totals

> Compute the wealth of each customer first and search the largest one.

**Two steps.** The totals are kept in an array, although only the largest is needed. In return, the matrix may be read in any order; here, bank by bank.

* Time: **O(m · n)** — each account once.
* Space: **O(m)** — one total per customer.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1672/v1/RichestCustomerWealth.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1672/v1/RichestCustomerWealthTest.java` | JUnit 6 tests |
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

* [v2-row-sums](../v2-row-sums/README.md): Row sums (`O(mn)` time, `O(1)` space)
