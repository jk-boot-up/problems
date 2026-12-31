# 2929. Distribute Candies Among Children II — v2: Inclusion and exclusion

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/distribute-candies-among-children-ii/)

## Problem

Return in how many ways `n` candies can be given to 3 children so that nobody gets more than `limit`.

**Example**
```
n = 5, limit = 2 → 3
n = 3, limit = 3 → 10
```

**Constraints**
* `1 <= n, limit <= 10^6`

## Approach: Inclusion and exclusion

> Count all distributions, subtract those in which a child gets too much, and correct for double counting.

**Stars and bars.** `n` candies can be split among 3 children in `(n + 2)(n + 1) / 2` ways. If one child surely gets more than the limit, give `limit + 1` candies in advance and distribute the rest freely. Subtract this 3 times, add back the cases with two such children 3 times, and subtract the case with all three.

* Time: **O(1)** — four terms.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2929/v2/DistributeCandies.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2929/v2/DistributeCandiesTest.java` | JUnit 6 tests |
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

* [v1-loop-over-the-first-child](../v1-loop-over-the-first-child/README.md): Loop over the first child (`O(min(n, limit))` time, `O(1)` space)
