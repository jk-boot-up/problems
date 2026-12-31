# 873. Length of Longest Fibonacci Subsequence — v2: DP over the last two elements

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/length-of-longest-fibonacci-subsequence/)

## Problem

`arr` is strictly increasing. Return the length of the longest subsequence of at least three elements in which each element from the third on is the sum of the two before it, or 0.

**Example**
```
[1,2,3,4,5,6,7,8]   → 5   (1,2,3,5,8)
[1,3,7,11,12,14,18] → 3
```

**Constraints**
* `3 <= arr.length <= 1000`

## Approach: DP over the last two elements

> The last two elements determine the one before them, which two pointers find.

**State = pair.** `length[j][k]` is the longest sequence ending with `arr[j], arr[k]`. For the last element `arr[k]`, look for pairs `i < j` with `arr[i] + arr[j] = arr[k]` using two pointers from both ends; then `length[j][k] = length[i][j] + 1`, starting with 2 for any pair.

* Time: **O(n²)** — a linear scan per last element.
* Space: **O(n²)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0873/v2/LongestFibonacciSubsequence.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0873/v2/LongestFibonacciSubsequenceTest.java` | JUnit 6 tests |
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

* [v1-follow-every-starting-pair](../v1-follow-every-starting-pair/README.md): Follow every starting pair (`O(n² log V)` time, `O(n)` space)
