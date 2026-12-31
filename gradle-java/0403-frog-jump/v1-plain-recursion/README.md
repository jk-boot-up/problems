# 403. Frog Jump — v1: Plain recursion

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/frog-jump/)

## Problem

Stones lie at increasing positions, the first at 0. The first jump must be 1 unit. After a jump of `k` units, the next one must be `k - 1`, `k` or `k + 1` units forward, landing on a stone. Return whether the frog can reach the last stone.

**Example**
```
[0,1,3,5,6,8,12,17]  → true
[0,1,2,3,4,8,9,11]   → false
```

**Constraints**
* `2 <= stones.length <= 2000`

## Approach: Plain recursion

> Try the three next jumps from each stone, depth first.

**Backtracking.** `cross(position, k)` succeeds if it is the last stone or one of the three next jumps leads to success. The same `(stone, k)` can be tried many times.

* Time: **O(3^n)** — three choices per stone.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0403/v1/FrogJump.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0403/v1/FrogJumpTest.java` | JUnit 6 tests |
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

* [v2-set-of-jump-lengths-per-stone](../v2-set-of-jump-lengths-per-stone/README.md): Set of jump lengths per stone (`O(n²)` time, `O(n²)` space)
