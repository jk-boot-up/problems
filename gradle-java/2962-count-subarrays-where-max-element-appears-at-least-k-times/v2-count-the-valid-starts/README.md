# 2962. Count Subarrays Where Max Element Appears at Least K Times — v2: Count the valid starts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-subarrays-where-max-element-appears-at-least-k-times/)

## Problem

Return the number of subarrays that contain the maximum of the whole array at least `k` times.

**Example**
```
[1,3,2,3,3], k = 2 → 6
[1,4,2,1], k = 3   → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Count the valid starts

> For each end, all starts before the k-th last maximum are valid.

**The left border marks the first invalid start.** Move `from` to the right as long as the window has `k` maxima. Afterwards, exactly the starts `0 … from - 1` give subarrays with at least `k` maxima that end here.

* Time: **O(n)** — both pointers only move forward.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2962/v2/MaximumAtLeastK.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2962/v2/MaximumAtLeastKTest.java` | JUnit 6 tests |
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

* [v1-list-of-the-positions](../v1-list-of-the-positions/README.md): List of the positions (`O(n)` time, `O(n)` space)
