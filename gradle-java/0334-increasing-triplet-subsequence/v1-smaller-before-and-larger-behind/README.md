# 334. Increasing Triplet Subsequence — v1: Smaller before and larger behind

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/increasing-triplet-subsequence/)

## Problem

Return `true` if there are indices `i < j < k` with `nums[i] < nums[j] < nums[k]`.

**Example**
```
[1,2,3,4,5] → true,   [5,4,3,2,1] → false,   [2,1,5,0,4,6] → true
```

**Constraints**
* `1 <= nums.length <= 5 * 10^5`

**Follow-up:** O(n) time, O(1) space.

## Approach: Smaller before and larger behind

> Test each number as the middle of the triplet.

**Two helper arrays.** The middle number needs a smaller one before it and a larger one behind it. The smallest number on the left and the largest one on the right are enough to decide.

* Time: **O(n)** — three passes.
* Space: **O(n)** — two arrays.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0334/v1/IncreasingTriplet.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0334/v1/IncreasingTripletTest.java` | JUnit 6 tests |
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

* [v2-two-smallest-tails](../v2-two-smallest-tails/README.md): Two smallest tails (`O(n)` time, `O(1)` space)
