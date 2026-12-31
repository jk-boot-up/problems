# 1004. Max Consecutive Ones III — v1: Extend from each start

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/max-consecutive-ones-iii/)

## Problem

Given a binary array and an integer `k`, return the longest run of `1`s you can get by flipping at most `k` zeros.

**Example**
```
nums = [1,1,1,0,0,0,1,1,1,1,0], k = 2 → 6
nums = [0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], k = 3 → 10
```

**Constraints**
* `1 <= nums.length <= 10^5`; `0 <= k <= nums.length`

## Approach: Extend from each start

> Go right until more than k zeros have been seen.

**Brute force.** Every start counts its zeros again.

* Time: **O(n²)** — up to `n` steps per start.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1004/v1/MaxConsecutiveOnesIII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1004/v1/MaxConsecutiveOnesIIITest.java` | JUnit 6 tests |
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

* [v2-sliding-window-with-a-zero-budget](../v2-sliding-window-with-a-zero-budget/README.md): Sliding window with a zero budget (`O(n)` time, `O(1)` space)
