# 1814. Count Nice Pairs in an Array — v1: Test all pairs

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-nice-pairs-in-an-array/)

## Problem

`rev(x)` reverses the digits of `x` (rev(120) = 21). Count the pairs `i < j` with `nums[i] + rev(nums[j]) == nums[j] + rev(nums[i])`, modulo `10^9 + 7`.

**Example**
```
[42,11,1,97]     → 2
[13,10,35,24,76] → 4
```

**Constraints**
* `1 <= n <= 10^5`, numbers up to `10^9`

## Approach: Test all pairs

> Check the condition for each pair directly.

**Brute force.** The reversed numbers are computed once in advance.

* Time: **O(n²)** — all pairs.
* Space: **O(n)** — the reversed numbers.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1814/v1/NicePairs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1814/v1/NicePairsTest.java` | JUnit 6 tests |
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

* [v2-separate-both-sides](../v2-separate-both-sides/README.md): Separate both sides (`O(n · d)` time, `O(n)` space)
