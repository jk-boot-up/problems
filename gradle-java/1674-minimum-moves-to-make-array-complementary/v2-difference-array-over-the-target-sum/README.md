# 1674. Minimum Moves to Make Array Complementary — v2: Difference array over the target sum

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-moves-to-make-array-complementary/)

## Problem

`n` is even. One move replaces an element with any number from 1 to `limit`. All sums `nums[i] + nums[n - 1 - i]` must become equal. Return the smallest number of moves.

**Example**
```
[1,2,4,3], limit = 4 → 1
[1,2,2,1], limit = 2 → 2
[1,2,1,2], limit = 2 → 0
```

**Constraints**
* `2 <= n <= 10^5`, `limit <= 10^5`

## Approach: Difference array over the target sum

> For each pair, the number of moves is constant on a few ranges of the target sum.

**Cost of a pair by target.** For a pair `a <= b`, the target `a + b` costs 0 moves. With one move, any target from `a + 1` to `b + limit` can be reached. All others need 2. Enter these changes into a difference array over the targets `2 … 2 · limit`; the smallest prefix sum is the answer.

* Time: **O(n + limit)** — four entries per pair, then one pass.
* Space: **O(limit)** — the difference array.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1674/v2/MakeComplementary.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1674/v2/MakeComplementaryTest.java` | JUnit 6 tests |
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

* [v1-test-every-target-sum](../v1-test-every-target-sum/README.md): Test every target sum (`O(n · limit)` time, `O(1)` space)
