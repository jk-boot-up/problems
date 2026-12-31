# 992. Subarrays with K Different Integers — v2: At most k minus at most k − 1

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/subarrays-with-k-different-integers/)

## Problem

Return the number of contiguous subarrays of `nums` that contain **exactly** `k` different integers.

**Example**
```
[1,2,1,2,3], k = 2 → 7
[1,2,1,3,4], k = 3 → 3
```

**Constraints**
* `1 <= nums.length <= 2 * 10^4`, `1 <= nums[i], k <= nums.length`

## Approach: At most k minus at most k − 1

> Counting "exactly k distinct" is hard to slide, but "at most k" is easy: subtract the two counts.

**Exactly = at most − at most.** For a fixed right end, the smallest left end with at most `k` distinct values only moves right, and every start from there on is
valid: that adds `right - left + 1` subarrays. Run this for `k` and for `k - 1`; the difference is the count with exactly `k`.

* Time: **O(n)** — two sliding passes.
* Space: **O(n)** — a counter per value.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0992/v2/SubarraysKDistinct.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0992/v2/SubarraysKDistinctTest.java` | JUnit 6 tests |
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

* [v1-extend-every-start](../v1-extend-every-start/README.md): Extend every start (`O(n²)` time, `O(n)` space)
