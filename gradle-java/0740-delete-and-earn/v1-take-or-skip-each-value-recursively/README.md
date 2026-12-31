# 740. Delete and Earn — v1: Take or skip each value recursively

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** 1D DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/delete-and-earn/)

## Problem

Pick a number `x` from `nums` to earn `x` points; then all numbers equal to `x - 1` and `x + 1` are deleted. Repeat. Return the maximum points.

**Example**
```
[3,4,2]        → 6
[2,2,3,3,3,4]  → 9
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`, `1 <= nums[i] <= 10^4`

## Approach: Take or skip each value recursively

> Go through the distinct values; taking one skips the next if it is a neighbour.

**Two choices per value.** Sort the distinct values. From position `i`, either skip it, or take all its copies and jump over the following value if it is `+1`.

* Time: **O(2^d)** — `d` distinct values without a cache.
* Space: **O(d)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0740/v1/DeleteAndEarn.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0740/v1/DeleteAndEarnTest.java` | JUnit 6 tests |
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

* [v2-house-robber-over-values](../v2-house-robber-over-values/README.md): House robber over values (`O(n + M)` time, `O(M)` space)
