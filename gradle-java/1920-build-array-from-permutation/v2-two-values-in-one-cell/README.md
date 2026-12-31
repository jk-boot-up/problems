# 1920. Build Array from Permutation — v2: Two values in one cell

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/build-array-from-permutation/)

## Problem

`nums` is a permutation of `0 … n-1`. Return the array with `ans[i] = nums[nums[i]]`.

**Example**
```
[0,2,1,5,3,4] → [0,1,2,4,5,3]
[5,0,1,2,3,4] → [4,5,0,1,2,3]
```

**Constraints**
* `1 <= n <= 1000`; follow-up: no extra array

## Approach: Two values in one cell

> All values are below n, so each cell can hold the old and the new value at the same time.

**Encoding.** Store `old + n · new`. The old value is the remainder modulo `n`, also after a cell was changed. In a second pass, dividing by `n` leaves the new value.

* Time: **O(n)** — two passes.
* Space: **O(1)** — the input array is changed.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1920/v2/ArrayFromPermutation.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1920/v2/ArrayFromPermutationTest.java` | JUnit 6 tests |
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

* [v1-new-array](../v1-new-array/README.md): New array (`O(n)` time, `O(n)` space)
