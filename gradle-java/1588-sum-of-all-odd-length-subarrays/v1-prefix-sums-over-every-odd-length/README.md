# 1588. Sum of All Odd Length Subarrays — v1: Prefix sums over every odd length

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/sum-of-all-odd-length-subarrays/)

## Problem

Return the sum of all elements of all **odd-length** subarrays of `arr`.

**Example**
```
[1,4,2,5,3] → 58
[1,2]       → 3
[10,11,12]  → 66
```

**Constraints**
* `1 <= arr.length <= 100`

## Approach: Prefix sums over every odd length

> Try every start and every odd length, reading each sum from prefix sums.

**Enumerate with prefix sums.** `prefix[j] - prefix[i]` is the sum of `arr[i..j-1]`. Loop over every start and every odd length.

* Time: **O(n²)** — one subtraction for each start and odd length.
* Space: **O(n)** — the prefix array.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1588/v1/SumOddLengthSubarrays.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1588/v1/SumOddLengthSubarraysTest.java` | JUnit 6 tests |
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

* [v2-contribution-counting](../v2-contribution-counting/README.md): Contribution counting (`O(n)` time, `O(1)` space)
