# 611. Valid Triangle Number — v2: Binary search for the third side

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-triangle-number/)

## Problem

Return the number of index triplets of `nums` whose values can be the sides of a triangle.

**Example**
```
[2,2,3,4] → 3
[4,2,3,4] → 4
```

**Constraints**
* `1 <= nums.length <= 1000`, `0 <= nums[i] <= 1000`

## Approach: Binary search for the third side

> For every two shorter sides, search how far the third side may go.

**Sorted lookup.** For `i < j`, the third side must be smaller than `nums[i] + nums[j]`. Binary search finds the first index that is too large; everything between `j` and it works.

* Time: **O(n² log n)** — a search for each pair.
* Space: **O(1)** — besides sorting.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0611/v2/ValidTriangleNumber.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0611/v2/ValidTriangleNumberTest.java` | JUnit 6 tests |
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

* [v1-test-all-triplets](../v1-test-all-triplets/README.md): Test all triplets (`O(n³)` time, `O(1)` space)
* [v3-fix-the-longest-side](../v3-fix-the-longest-side/README.md): Fix the longest side (`O(n²)` time, `O(1)` space)
