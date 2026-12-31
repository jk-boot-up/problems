# 941. Valid Mountain Array — v2: Climb from both sides

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-mountain-array/)

## Problem

An array is a mountain if it has at least 3 elements, first rises strictly and then falls strictly, both at least once. Return whether `arr` is one.

**Example**
```
[2,1]     → false
[3,5,5]   → false
[0,3,2,1] → true
```

**Constraints**
* `1 <= arr.length <= 10^4`

## Approach: Climb from both sides

> One climber starts on the left, one on the right; they must meet at the same peak.

**Two pointers.** Both go up as long as the next value is larger. In a mountain, they stop at the same index, and it is not one of the ends.

* Time: **O(n)** — each pointer passes the array at most once.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0941/v2/ValidMountain.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0941/v2/ValidMountainTest.java` | JUnit 6 tests |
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

* [v1-walk-up-then-down](../v1-walk-up-then-down/README.md): Walk up, then down (`O(n)` time, `O(1)` space)
