# 1696. Jump Game VI — v2: Max-heap

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Queue &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/jump-game-vi/)

## Problem

Start at index 0 and jump at most `k` steps forward each time until the last index. The score is the sum of all visited numbers. Return the largest score.

**Example**
```
[1,-1,-2,4,-7,3], k = 2 → 7   (1, -1, 4, 3)
[10,-5,-2,4,0,3], k = 3 → 17
```

**Constraints**
* `1 <= nums.length, k <= 10^5`

## Approach: Max-heap

> Take the best score from a heap and throw away tops that are out of reach.

**Lazy deletion.** The heap may contain old indices. Remove them only when they are on top; the first reachable top is the maximum.

* Time: **O(n log n)** — each index is added and removed at most once.
* Space: **O(n)** — the heap.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1696/v2/JumpGameSix.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1696/v2/JumpGameSixTest.java` | JUnit 6 tests |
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

* [v1-plain-dp](../v1-plain-dp/README.md): Plain DP (`O(n · k)` time, `O(n)` space)
* [v3-monotonic-deque](../v3-monotonic-deque/README.md): Monotonic deque (`O(n)` time, `O(n)` space)
