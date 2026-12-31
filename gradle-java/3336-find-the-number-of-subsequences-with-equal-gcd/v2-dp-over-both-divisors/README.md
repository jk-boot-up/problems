# 3336. Find the Number of Subsequences With Equal GCD — v2: DP over both divisors

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-number-of-subsequences-with-equal-gcd/)

## Problem

Count the pairs of non-empty subsequences of `nums` that have no index in common and the same greatest common divisor, modulo `10^9 + 7`. The order of the two matters.

**Example**
```
[1,2,3,4]  → 10
[10,20,30] → 2
[1,1,1,1]  → 50
```

**Constraints**
* `1 <= nums.length, nums[i] <= 200`

## Approach: DP over both divisors

> Each number goes to the first, the second or neither subsequence; only both greatest common divisors matter.

**State = two divisors.** `ways[a][b]` counts the assignments so far with the divisors `a` and `b`; 0 stands for an empty subsequence, since `gcd(0, x) = x`. For every number, each state goes on in three ways: skip, `gcd(a, x)`, or `gcd(b, x)`. At the end, add `ways[g][g]` for all `g > 0`. A precomputed gcd table saves time.

* Time: **O(n · V²)** — `V` is the largest number.
* Space: **O(V²)** — two tables.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3336/v2/EqualGcdSubsequences.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3336/v2/EqualGcdSubsequencesTest.java` | JUnit 6 tests |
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

* [v1-try-all-assignments](../v1-try-all-assignments/README.md): Try all assignments (`O(3^n)` time, `O(n)` space)
