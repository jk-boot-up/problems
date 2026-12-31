# 368. Largest Divisible Subset — v2: Sort and chain divisors

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/largest-divisible-subset/)

## Problem

Return the largest subset of the different positive numbers `nums` in which for each pair one number divides the other. Any largest subset is accepted.

**Example**
```
[1,2,3]   → [1,2]   (or [1,3])
[1,2,4,8] → [1,2,4,8]
```

**Constraints**
* `1 <= nums.length <= 1000`, `1 <= nums[i] <= 2 * 10^9`

## Approach: Sort and chain divisors

> In sorted order, a number only has to be divisible by the last one of a chain.

**Longest chain.** After sorting, if `x` is divisible by the largest number of a set, it is divisible by all others too. `size[i]` is the longest chain ending at `i`; `before[i]` remembers the previous element so that the chain can be read back.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — two arrays.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0368/v2/LargestDivisibleSubset.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0368/v2/LargestDivisibleSubsetTest.java` | JUnit 6 tests |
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

* [v1-take-or-skip](../v1-take-or-skip/README.md): Take or skip (`O(2^n)` time, `O(n)` space)
