# 228. Summary Ranges — v2: Jump to the end of each run

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Intervals &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/summary-ranges/)

## Problem

`nums` is sorted and has no duplicates. Return the smallest sorted list of ranges that covers every number exactly. A range
`[a,b]` is written `"a->b"` if `a != b`, else `"a"`.

**Example 1**
```
Input:  nums = [0,1,2,4,5,7]
Output: ["0->2","4->5","7"]
```

**Example 2**
```
Input:  nums = [0,2,3,4,6,8,9]
Output: ["0","2->4","6","8->9"]
```

**Constraints**
* `0 <= nums.length <= 20`; values fit in 32-bit integers; sorted, unique.

## Approach: Jump to the end of each run

> In a run, number and index grow together, which a binary search can use.

**Exponential and binary search.** In a run from `start`, `nums[i] - nums[start]` equals `i - start`. This is true up to the end of the run and false afterwards, so the end can be searched in doubling steps. Long runs are skipped quickly; for many short runs, it is not better than one pass.

* Time: **O(r · log n)** — `r` runs; at most O(n), since a run of length `l` needs O(log l) steps.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0228/v2/SummaryRanges.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0228/v2/SummaryRangesTest.java` | JUnit 6 tests |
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

* [v1-single-scan](../v1-single-scan/README.md): Single scan (`O(n)` time, `O(1)` space)
