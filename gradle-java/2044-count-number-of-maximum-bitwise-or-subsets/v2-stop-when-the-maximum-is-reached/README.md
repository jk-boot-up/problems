# 2044. Count Number of Maximum Bitwise-OR Subsets — v2: Stop when the maximum is reached

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-number-of-maximum-bitwise-or-subsets/)

## Problem

The largest possible OR of a subset is the OR of all numbers. Return how many non-empty subsets reach it; subsets with different indices are different.

**Example**
```
[3,1]     → 2
[2,2,2]   → 7
[3,2,1,5] → 6
```

**Constraints**
* `1 <= nums.length <= 16`

## Approach: Stop when the maximum is reached

> As soon as a subset has the maximum OR, all ways to continue it count at once.

**Take or leave, with a shortcut.** Decide for each number whether it belongs to the subset. OR never loses bits, so once the maximum is reached, the remaining `r` numbers can be chosen freely: `2^r` subsets.

* Time: **O(2^n)** — in the worst case; the shortcut often saves most of it.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2044/v2/MaximumOrSubsets.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2044/v2/MaximumOrSubsetsTest.java` | JUnit 6 tests |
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

* [v1-all-subsets-as-bitmasks](../v1-all-subsets-as-bitmasks/README.md): All subsets as bitmasks (`O(2^n)` time, `O(2^n)` space)
