# 1306. Jump Game III — v2: Breadth-first search

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/jump-game-iii/)

## Problem

From index `i`, you can jump to `i + arr[i]` or `i - arr[i]` inside the array. Return whether an index with the value 0 can be reached from `start`.

**Example**
```
[4,2,3,0,3,1,2], start = 5 → true
[4,2,3,0,3,1,2], start = 0 → true
[3,0,2,1,2], start = 2     → false
```

**Constraints**
* up to `5 * 10^4` numbers

## Approach: Breadth-first search

> Each index is a node with at most two edges; search for a zero.

**Graph search.** Put the start into a queue. For each index taken out: a 0 ends the search; otherwise, add both targets if they are inside and new. Marks prevent endless loops.

* Time: **O(n)** — each index at most once.
* Space: **O(n)** — marks and queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1306/v2/JumpGameThree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1306/v2/JumpGameThreeTest.java` | JUnit 6 tests |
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

* [v1-recursion-with-marks-in-the-array](../v1-recursion-with-marks-in-the-array/README.md): Recursion with marks in the array (`O(n)` time, `O(n)` space)
