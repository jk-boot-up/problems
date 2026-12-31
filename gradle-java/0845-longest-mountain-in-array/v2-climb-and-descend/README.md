# 845. Longest Mountain in Array — v2: Climb and descend

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-mountain-in-array/)

## Problem

A mountain has at least 3 elements, rises strictly to a peak and then falls strictly. Return the length of the longest contiguous mountain in `arr`, or 0.

**Example**
```
[2,1,4,7,3,2,5] → 5   (1,4,7,3,2)
[2,2,2]         → 0
```

**Constraints**
* `1 <= arr.length <= 10^4`

## Approach: Climb and descend

> From the foot of a slope go up, then down; the next mountain cannot start before this one ends.

**One walk.** Starting at `foot`, go up while the values rise, then down while they fall. If there were steps in both directions, it is a mountain. Continue at its end, because a new rise can only begin there. If nothing moved, step one ahead.

* Time: **O(n)** — every element is passed a constant number of times.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0845/v2/LongestMountain.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0845/v2/LongestMountainTest.java` | JUnit 6 tests |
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

* [v1-lengths-of-both-slopes](../v1-lengths-of-both-slopes/README.md): Lengths of both slopes (`O(n)` time, `O(n)` space)
