# 1049. Last Stone Weight II — v2: Subset sums up to half

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/last-stone-weight-ii/)

## Problem

Smash two stones: equal ones vanish, otherwise a stone with the difference remains. Return the smallest possible weight of the last stone (0 if none is left).

**Example**
```
[2,7,4,1,8,1]    → 1
[31,26,33,21,40] → 5
```

**Constraints**
* `1 <= stones.length <= 30`, `1 <= stones[i] <= 100`

## Approach: Subset sums up to half

> Every order of smashing gives each stone a plus or a minus, so divide the stones into two groups as equal as possible.

**Partition problem.** The last weight is the difference of two groups of stones, and any division can be reached. Find the largest subset sum `s` that is at most half of the total; the answer is `total - 2s`. The table marks reachable sums and is updated from high to low, so that each stone is used once.

* Time: **O(n · W)** — `W` is half of the total weight.
* Space: **O(W)** — the reachable sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1049/v2/LastStoneWeight.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1049/v2/LastStoneWeightTest.java` | JUnit 6 tests |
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

* [v1-try-all-signs](../v1-try-all-signs/README.md): Try all signs (`O(2^n)` time, `O(n)` space)
