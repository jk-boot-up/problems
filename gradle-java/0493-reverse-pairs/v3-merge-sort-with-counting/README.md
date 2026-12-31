# 493. Reverse Pairs — v3: Merge sort with counting

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Divide & Conquer &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-pairs/)

## Problem

Return the number of pairs `i < j` with `nums[i] > 2 * nums[j]`.

**Example**
```
[1,3,2,3,1] → 2
[2,4,3,5,1] → 3
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`, values fit in `int`

## Approach: Merge sort with counting

> When both halves are sorted, one pointer counts for each left number how many right ones are less than half of it.

**Count before merging.** Pairs lie within the left half, within the right half, or across. For the cross pairs, both halves are already sorted: as the left number grows, the pointer into the right half only moves forward. Then merge as usual. `2 * nums[j]` needs `long`.

* Time: **O(n log n)** — log n levels with linear work.
* Space: **O(n)** — the buffer for merging.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0493/v3/ReversePairs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0493/v3/ReversePairsTest.java` | JUnit 6 tests |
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

* [v1-all-pairs](../v1-all-pairs/README.md): All pairs (`O(n²)` time, `O(1)` space)
* [v2-fenwick-tree-over-sorted-values](../v2-fenwick-tree-over-sorted-values/README.md): Fenwick tree over sorted values (`O(n log n)` time, `O(n)` space)
