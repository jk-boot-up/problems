# 673. Number of Longest Increasing Subsequence — v1: Try all subsequences

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-longest-increasing-subsequence/)

## Problem

Return the number of **longest strictly increasing** subsequences of `nums`.

**Example**
```
[1,3,5,4,7] → 2   ([1,3,4,7] and [1,3,5,7])
[2,2,2,2,2] → 5   (each single element)
```

**Constraints**
* `1 <= nums.length <= 2000`

## Approach: Try all subsequences

> Extend each increasing subsequence and count the longest ones.

**Backtracking.** Every increasing subsequence is built once. A longer one resets the counter, an equally long one increases it.

* Time: **O(2ⁿ)** — for increasing numbers.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0673/v1/NumberOfLIS.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0673/v1/NumberOfLISTest.java` | JUnit 6 tests |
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

* [v2-length-and-count-dp](../v2-length-and-count-dp/README.md): Length and count DP (`O(n²)` time, `O(n)` space)
