# 2210. Count Hills and Valleys in an Array — v2: Remember the last different value

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-hills-and-valleys-in-an-array/)

## Problem

Equal neighbours form one group. A group is a hill if the closest different values on both sides are smaller, and a valley if both are larger. Groups at the border do not count. Return the number of hills and valleys.

**Example**
```
[2,4,1,1,6,5] → 3
[6,6,5,5,4,1] → 0
```

**Constraints**
* `3 <= n <= 100`

## Approach: Remember the last different value

> Skip equal neighbours and keep the last value that was different.

**Test at the end of a group.** At index `i` with `nums[i] != nums[i + 1]`, a group ends. Its right neighbour is `nums[i + 1]`, its left neighbour is the last different value `left`. Both must be on the same side. Afterwards, this group becomes the new left neighbour.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2210/v2/HillsAndValleys.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2210/v2/HillsAndValleysTest.java` | JUnit 6 tests |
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

* [v1-search-both-neighbours](../v1-search-both-neighbours/README.md): Search both neighbours (`O(n²)` time, `O(1)` space)
