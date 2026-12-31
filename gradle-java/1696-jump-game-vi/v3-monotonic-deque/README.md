# 1696. Jump Game VI — v3: Monotonic deque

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

## Approach: Monotonic deque

> Keep the best scores of the last k positions in a deque; the front is always the maximum.

**DP with a sliding maximum.** `score[i] = nums[i] + max(score[i - k .. i - 1])`. A deque holds indices with falling scores. Drop the front when it is out of reach, and drop scores at the back that are not better than the new one: they can never be the maximum again.

* Time: **O(n)** — each index enters and leaves the deque once.
* Space: **O(n)** — scores; the deque holds up to `k` indices.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1696/v3/JumpGameSix.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1696/v3/JumpGameSixTest.java` | JUnit 6 tests |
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
* [v2-max-heap](../v2-max-heap/README.md): Max-heap (`O(n log n)` time, `O(n)` space)
