# 2270. Number of Ways to Split Array — v2: Running left sum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-ways-to-split-array/)

## Problem

A split at index `i` (with `0 <= i < n - 1`) is valid if the sum of the first `i + 1` numbers is at least the sum of the remaining ones. Return the number of valid splits.

**Example**
```
[10,4,-8,7] → 2
[2,3,1,0]   → 2
```

**Constraints**
* `2 <= n <= 10^5`, numbers from `-10^5` to `10^5`

## Approach: Running left sum

> The right sum is the total minus the left sum.

**Two sums.** Move one number after the other from the right side to the left and compare. The sums can exceed the range of `int`.

* Time: **O(n)** — two passes.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2270/v2/WaysToSplit.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2270/v2/WaysToSplitTest.java` | JUnit 6 tests |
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

* [v1-add-up-both-sides-again](../v1-add-up-both-sides-again/README.md): Add up both sides again (`O(n²)` time, `O(1)` space)
