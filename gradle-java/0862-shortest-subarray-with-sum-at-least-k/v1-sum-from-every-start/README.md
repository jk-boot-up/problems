# 862. Shortest Subarray with Sum at Least K — v1: Sum from every start

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Queue &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-subarray-with-sum-at-least-k/)

## Problem

`nums` may contain negative numbers. Return the length of the shortest non-empty contiguous subarray with a sum of at least `k`, or -1.

**Example**
```
[1], k = 1      → 1
[1,2], k = 4    → -1
[2,-1,2], k = 3 → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= k <= 10^9`

## Approach: Sum from every start

> Extend each start until the sum is large enough.

**Brute force.** With negative numbers a simple sliding window fails, but for a fixed start the first end that reaches `k` is the best one.

* Time: **O(n²)** — every start and end.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0862/v1/ShortestSubarrayAtLeastK.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0862/v1/ShortestSubarrayAtLeastKTest.java` | JUnit 6 tests |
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

* [v2-monotonic-deque-of-prefix-sums](../v2-monotonic-deque-of-prefix-sums/README.md): Monotonic deque of prefix sums (`O(n)` time, `O(n)` space)
