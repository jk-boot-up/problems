# 801. Minimum Swaps To Make Sequences Increasing — v2: Swapped or not

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-swaps-to-make-sequences-increasing/)

## Problem

One operation swaps `nums1[i]` with `nums2[i]`. Return the fewest operations that make both arrays strictly increasing (always possible).

**Example**
```
[1,3,5,4], [1,2,3,7]       → 1
[0,3,5,8,9], [2,1,4,6,9]   → 1
```

**Constraints**
* `2 <= n <= 10^5`

## Approach: Swapped or not

> For each index, keep the lowest cost for both possibilities: kept and swapped.

**Only the previous index matters.** If both arrays increase directly, index `i` must be treated like `i - 1`: both kept or both swapped. If they increase crosswise (`nums1[i] > nums2[i-1]` and `nums2[i] > nums1[i-1]`), exactly one of the two may be swapped. If both hold, take the cheaper way.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two values.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0801/v2/SwapsForIncreasing.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0801/v2/SwapsForIncreasingTest.java` | JUnit 6 tests |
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

* [v1-try-both-choices](../v1-try-both-choices/README.md): Try both choices (`O(2^n)` time, `O(n)` space)
