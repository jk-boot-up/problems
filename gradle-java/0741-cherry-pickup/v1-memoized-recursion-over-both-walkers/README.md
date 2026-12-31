# 741. Cherry Pickup — v1: Memoized recursion over both walkers

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/cherry-pickup/)

## Problem

An `n x n` grid holds `1` (cherry), `0` (empty) or `-1` (thorn). Walk from the top-left to the bottom-right moving right or down, then back moving left or up,
picking up cherries (each only once) and avoiding thorns. Return the most cherries, or `0` if there is no way through.

**Example**
```
[[0,1,-1],[1,0,-1],[1,1,1]]  → 5
[[1,1,-1],[1,-1,1],[-1,1,1]] → 0
```

**Constraints**
* `1 <= n <= 50`, both corners are free of thorns

## Approach: Memoized recursion over both walkers

> Recurse on (r1, c1, r2) with a cache; the fourth coordinate follows from the step count.

**Top-down.** `best(r1, c1, r2)` is the most cherries both walkers can still collect; `c2 = r1 + c1 - r2`. Try all four combinations of moves and cache the result.
Same number of states as the table, but all of them stay in memory.

* Time: **O(n³)** — states, four moves each.
* Space: **O(n³)** — the cache.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0741/v1/CherryPickup.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0741/v1/CherryPickupTest.java` | JUnit 6 tests |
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

* [v2-two-walkers-at-once](../v2-two-walkers-at-once/README.md): Two walkers at once (`O(n³)` time, `O(n²)` space)
