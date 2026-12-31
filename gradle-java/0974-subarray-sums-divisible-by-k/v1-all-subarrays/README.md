# 974. Subarray Sums Divisible by K — v1: All subarrays

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subarray-sums-divisible-by-k/)

## Problem

Return the number of non-empty contiguous subarrays whose sum is divisible by `k`.

**Example**
```
[4,5,0,-2,-3,1], k = 5 → 7
[5], k = 9             → 0
```

**Constraints**
* `1 <= nums.length <= 3 * 10^4`, `2 <= k <= 10^4`

## Approach: All subarrays

> Add up from every start and test each sum.

**Brute force.** Keep a running sum for each start and count the ends where it is divisible.

* Time: **O(n²)** — every start and end.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0974/v1/SubarraysDivisibleByK.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0974/v1/SubarraysDivisibleByKTest.java` | JUnit 6 tests |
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

* [v2-prefix-remainders](../v2-prefix-remainders/README.md): Prefix remainders (`O(n)` time, `O(k)` space)
