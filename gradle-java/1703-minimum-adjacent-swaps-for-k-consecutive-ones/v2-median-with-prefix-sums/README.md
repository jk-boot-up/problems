# 1703. Minimum Adjacent Swaps for K Consecutive Ones — v2: Median with prefix sums

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-adjacent-swaps-for-k-consecutive-ones/)

## Problem

`nums` contains only 0 and 1. A move swaps two neighbours. Return the fewest moves so that `k` ones stand next to each other.

**Example**
```
[1,0,0,1,0,1], k = 2     → 1
[1,0,0,0,0,0,1,1], k = 3 → 5
[1,1,0,1], k = 2         → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= number of ones`

## Approach: Median with prefix sums

> Subtract from each position its rank; then all ones must move to the same place, best to the median.

**Remove the offsets.** The chosen ones are neighbours in the list of positions `p`. Their targets are `t, t + 1, t + 2, …`, so with `q[i] = p[i] - i` all have to reach the same value. The sum of distances is smallest at the median. Prefix sums over `q` give the cost of each window in constant time: sum on the right minus sum on the left, corrected by the median if `k` is even.

* Time: **O(n)** — one pass for `q`, one over the windows.
* Space: **O(n)** — prefix sums.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1703/v2/ConsecutiveOnes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1703/v2/ConsecutiveOnesTest.java` | JUnit 6 tests |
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

* [v1-add-up-every-window](../v1-add-up-every-window/README.md): Add up every window (`O(n · k)` time, `O(n)` space)
