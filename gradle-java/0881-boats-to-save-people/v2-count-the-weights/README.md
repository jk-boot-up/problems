# 881. Boats to Save People — v2: Count the weights

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/boats-to-save-people/)

## Problem

Each boat carries at most two people with total weight at most `limit` (every person weighs at most `limit`). Return the minimum number of
boats.

**Example**
```
people = [1,2], limit = 3 → 1,   [3,2,2,1], limit = 3 → 3,   [3,5,3,4], limit = 5 → 4
```

**Constraints**
* `1 <= people.length <= 5 * 10^4`

## Approach: Count the weights

> Counting sort replaces the comparison sort before the same pairing.

**Weights as indices.** No person is heavier than `limit`, so one counter per weight is enough. The two pointers move over weights instead of persons: the heaviest one takes the lightest one along if both fit.

* Time: **O(n + limit)** — counting, and each pointer moves over all weights once.
* Space: **O(limit)** — the counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0881/v2/BoatsToSavePeople.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0881/v2/BoatsToSavePeopleTest.java` | JUnit 6 tests |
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

* [v1-sort-two-pointers](../v1-sort-two-pointers/README.md): Sort + two pointers (`O(n log n)` time, `O(log n)` space)
