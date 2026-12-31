# 2929. Distribute Candies Among Children II — v1: Loop over the first child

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

## Approach: Loop over the first child

> For a fixed first share, the possible shares of the second child form an interval.

**One loop, one formula.** With `rest` candies left, the second child gets between `max(0, rest - limit)` and `min(rest, limit)`. The third gets what remains.

* Time: **O(min(n, limit))** — one step per share of the first child.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2929/v1/DistributeCandies.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2929/v1/DistributeCandiesTest.java` | JUnit 6 tests |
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

* [v2-inclusion-and-exclusion](../v2-inclusion-and-exclusion/README.md): Inclusion and exclusion (`O(1)` time, `O(1)` space)
