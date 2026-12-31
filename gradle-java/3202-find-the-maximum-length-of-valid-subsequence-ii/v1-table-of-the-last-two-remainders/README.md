# 3202. Find the Maximum Length of Valid Subsequence II — v1: Table of the last two remainders

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-maximum-length-of-valid-subsequence-ii/)

## Problem

A subsequence is valid if the sums of all pairs of neighbours have the same remainder when divided by `k`. Return the length of the longest one.

**Example**
```
[1,2,3,4,5], k = 2   → 5
[1,4,2,3,1,4], k = 3 → 4   ([1,4,1,4])
```

**Constraints**
* `2 <= nums.length <= 1000`, `1 <= k <= 1000`

## Approach: Table of the last two remainders

> In a valid subsequence the remainders alternate, so the last two describe it completely.

**State = last two.** If all neighbouring sums agree, the remainders are `a, b, a, b, …`. `length[a][b]` is the longest one that ends with `a, b`. A new number with remainder `x` extends every sequence that ends with `x, a` to one that ends with `a, x`.

* Time: **O(n · k)** — all `k` partners for each number.
* Space: **O(k²)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3202/v1/ValidSubsequenceTwo.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3202/v1/ValidSubsequenceTwoTest.java` | JUnit 6 tests |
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

* [v2-fix-the-common-remainder](../v2-fix-the-common-remainder/README.md): Fix the common remainder (`O(n · k)` time, `O(k)` space)
