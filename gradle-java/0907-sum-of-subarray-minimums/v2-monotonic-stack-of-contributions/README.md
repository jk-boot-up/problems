# 907. Sum of Subarray Minimums — v2: Monotonic stack of contributions

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Monotonic Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-subarray-minimums/)

## Problem

Return the sum of `min(b)` over every contiguous subarray `b` of `arr`, modulo `10^9 + 7`.

**Example**
```
[3,1,2,4]        → 17   (3+1+2+4 + 1+1+2 + 1+1 + 1)
[11,81,94,43,3]  → 444
```

**Constraints**
* `1 <= arr.length, arr[i] <= 3 * 10^4`

## Approach: Monotonic stack of contributions

> Ask how many subarrays each element is the minimum of, instead of finding the minimum of each subarray.

**Contribution of each element.** `arr[i]` is the minimum of all subarrays that stay between the previous smaller element at `l` and the next smaller-or-equal element at
`r`: `(i - l) * (r - i)` of them. A stack of rising values finds both borders: when an element is popped, the new element is its right border and
the one below it on the stack is its left border. Treating equal values as smaller on only one side avoids double counting.

* Time: **O(n)** — each index is pushed and popped once.
* Space: **O(n)** — the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0907/v2/SumSubarrayMins.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0907/v2/SumSubarrayMinsTest.java` | JUnit 6 tests |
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

* [v1-running-minimum-from-every-start](../v1-running-minimum-from-every-start/README.md): Running minimum from every start (`O(n²)` time, `O(1)` space)
