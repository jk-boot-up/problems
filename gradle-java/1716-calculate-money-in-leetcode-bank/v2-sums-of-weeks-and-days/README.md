# 1716. Calculate Money in Leetcode Bank — v2: Sums of weeks and days

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/calculate-money-in-leetcode-bank/)

## Problem

On the first Monday, 1 dollar is saved. Each day until Sunday, it is 1 dollar more than the day before; each Monday, 1 dollar more than the last Monday. Return the total after `n` days.

**Example**
```
n = 4  → 10   (1 + 2 + 3 + 4)
n = 10 → 37   (28 + 2 + 3 + 4)
n = 20 → 96
```

**Constraints**
* `1 <= n <= 1000`

## Approach: Sums of weeks and days

> Full weeks form an arithmetic sequence, and so do the remaining days.

**Two formulas.** The first week gives 28, each further week 7 more: `w` weeks give `28w + 7 · w(w-1)/2`. The remaining `d` days begin with `w + 1` and give `d(w+1) + d(d-1)/2`.

* Time: **O(1)** — two arithmetic series with direct formulas.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1716/v2/LeetcodeBank.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1716/v2/LeetcodeBankTest.java` | JUnit 6 tests |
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

* [v1-day-by-day](../v1-day-by-day/README.md): Day by day (`O(n)` time, `O(1)` space)
