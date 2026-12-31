# 2104. Sum of Subarray Ranges — v2: Contribution as maximum and minimum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-subarray-ranges/)

## Problem

The range of a subarray is its largest minus its smallest element. Return the sum of the ranges of all subarrays.

**Example**
```
[1,2,3]        → 4
[1,3,3]        → 4
[4,-2,-3,4,1]  → 59
```

**Constraints**
* `1 <= nums.length <= 1000`

## Approach: Contribution as maximum and minimum

> Count for each element in how many subarrays it is the maximum and in how many the minimum.

**Sum of maxima minus sum of minima.** A stack with falling values finds for every element the next larger one on both sides. If an element at `i` is the maximum between the borders `l` and `r`, this holds for `(i - l) · (r - i)` subarrays. For equal values, one side is strict and the other is not, so that nothing is counted twice. For the minima, run the same with negated values.

* Time: **O(n)** — each index is pushed and popped once per run.
* Space: **O(n)** — the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2104/v2/SumOfSubarrayRanges.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2104/v2/SumOfSubarrayRangesTest.java` | JUnit 6 tests |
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

* [v1-extend-every-subarray](../v1-extend-every-subarray/README.md): Extend every subarray (`O(n²)` time, `O(1)` space)
