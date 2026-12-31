# 414. Third Maximum Number — v2: Three variables

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/third-maximum-number/)

## Problem

Return the third largest *different* value of `nums`, or the largest one if there are fewer than three.

**Example**
```
[3,2,1]   → 1
[1,2]     → 2
[2,2,3,1] → 1
```

**Constraints**
* `1 <= nums.length <= 10^4`, any `int` values

## Approach: Three variables

> Keep the three largest different values while passing through the array.

**A small podium.** Skip values that are already on the podium. A larger value moves the lower places down. `null` marks an empty place, which also works when `Integer.MIN_VALUE` occurs in the array.

* Time: **O(n)** — constant work per element.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0414/v2/ThirdMaximum.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0414/v2/ThirdMaximumTest.java` | JUnit 6 tests |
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

* [v1-sort](../v1-sort/README.md): Sort (`O(n log n)` time, `O(1)` space)
