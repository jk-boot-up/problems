# 1262. Greatest Sum Divisible by Three — v2: Best sum per remainder

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/greatest-sum-divisible-by-three/)

## Problem

Return the largest sum of elements of `nums` that is divisible by three (0 if nothing fits).

**Example**
```
[3,6,5,1,8] → 18
[4]         → 0
[1,2,3,4,4] → 12
```

**Constraints**
* `1 <= nums.length <= 4 * 10^4`

## Approach: Best sum per remainder

> Keep the largest sum for each remainder modulo 3 and extend it by every number.

**Three states.** `best[r]` is the largest sum with remainder `r`, impossible ones start very low. Each number can be added to all three old sums, which leads to the remainder `(r + x) % 3`.

* Time: **O(n)** — three updates per number.
* Space: **O(1)** — three values.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1262/v2/GreatestSumDivisibleByThree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1262/v2/GreatestSumDivisibleByThreeTest.java` | JUnit 6 tests |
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

* [v1-remove-as-little-as-possible](../v1-remove-as-little-as-possible/README.md): Remove as little as possible (`O(n)` time, `O(1)` space)
