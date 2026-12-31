# 560. Subarray Sum Equals K — v1: Extend every start

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subarray-sum-equals-k/)

## Problem

Return the number of contiguous subarrays of `nums` whose sum equals `k`.

**Example**
```
nums = [1,1,1], k = 2 → 2,   nums = [1,2,3], k = 3 → 2
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`; `-1000 <= nums[i] <= 1000`

## Approach: Extend every start

> Add numbers one by one from each start index.

**Brute force with a running sum.** For a fixed start, each step to the right adds only one number. Do not stop at a match, because negative numbers and zeros can produce further ones.

* Time: **O(n²)** — all subarrays.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0560/v1/SubarraySumEqualsK.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0560/v1/SubarraySumEqualsKTest.java` | JUnit 6 tests |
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

* [v2-prefix-sums-hash-map](../v2-prefix-sums-hash-map/README.md): Prefix sums + hash map (`O(n)` time, `O(n)` space)
