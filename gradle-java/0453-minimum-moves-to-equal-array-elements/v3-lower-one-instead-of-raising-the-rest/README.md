# 453. Minimum Moves to Equal Array Elements — v3: Lower one instead of raising the rest

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-moves-to-equal-array-elements/)

## Problem

In one move, increase `n - 1` elements of `nums` by 1. Return the minimum number of moves until all elements are equal.

**Example**
```
[1,2,3] → 3
[1,1,1] → 0
```

**Constraints**
* `1 <= n <= 10^5`, `-10^9 <= nums[i] <= 10^9`

## Approach: Lower one instead of raising the rest

> Raising all but one by 1 looks, relatively, the same as lowering that one by 1.

**Only differences matter.** The move changes the differences exactly as if the left-out element were decreased by 1. Then everything must come down to the minimum, which takes `sum - n · min` moves.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0453/v3/MinMovesEqual.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0453/v3/MinMovesEqualTest.java` | JUnit 6 tests |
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

* [v1-play-the-moves](../v1-play-the-moves/README.md): Play the moves (`O(n · M)` time, `O(1)` space)
* [v2-sort-and-add-differences](../v2-sort-and-add-differences/README.md): Sort and add differences (`O(n log n)` time, `O(1)` space)
