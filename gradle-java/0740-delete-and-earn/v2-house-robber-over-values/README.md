# 740. Delete and Earn — v2: House robber over values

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

## Approach: House robber over values

> Taking a value forbids its two neighbours, so sum equal numbers and solve it like House Robber.

**All copies or none.** Once `x` is taken, its neighbours are gone, so all copies of `x` can be taken too: worth `x · count(x)`. Neighbouring values exclude each other, like neighbouring houses. Keep the
best with and without the previous value.

* Time: **O(n + M)** — `M` is the largest value.
* Space: **O(M)** — points per value.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0740/v2/DeleteAndEarn.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0740/v2/DeleteAndEarnTest.java` | JUnit 6 tests |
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

* [v1-take-or-skip-each-value-recursively](../v1-take-or-skip-each-value-recursively/README.md): Take or skip each value recursively (`O(2^d)` time, `O(d)` space)
