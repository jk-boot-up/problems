# 2439. Minimize Maximum of Array — v2: Average of each prefix

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimize-maximum-of-array/)

## Problem

One operation chooses an index `i > 0` with `nums[i] > 0`, decreases `nums[i]` by 1 and increases `nums[i-1]` by 1. Return the smallest possible maximum after any number of operations.

**Example**
```
[3,7,1,6] → 5
[10,1]    → 10
```

**Constraints**
* up to `10^5` numbers up to `10^9`

## Approach: Average of each prefix

> Values can only move to the left, so each prefix keeps at least its own sum.

**Lower limit that is reached.** The sum of the first `i + 1` numbers can never become smaller, so the maximum is at least their average, rounded up. The largest of these averages is also sufficient, because everything above it can be pushed to the left.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2439/v2/MinimizeMaximum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2439/v2/MinimizeMaximumTest.java` | JUnit 6 tests |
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

* [v1-binary-search-over-the-maximum](../v1-binary-search-over-the-maximum/README.md): Binary search over the maximum (`O(n log V)` time, `O(1)` space)
