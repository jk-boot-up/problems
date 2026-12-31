# 1695. Maximum Erasure Value — v2: Jump with last positions

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-erasure-value/)

## Problem

Return the largest sum of a subarray whose elements are all different.

**Example**
```
[4,2,4,5,6]         → 17   (2 + 4 + 5 + 6)
[5,2,1,2,5,2,1,2,5] → 8
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= nums[i] <= 10^4`

## Approach: Jump with last positions

> Prefix sums and the last position of each value make single removals unnecessary.

**Direct jump.** The start moves at once behind the last occurrence of the current value. The sum is a difference of two prefix sums.

* Time: **O(n)** — constant work per element.
* Space: **O(n + V)** — prefix sums and positions for `V = 10^4` values.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1695/v2/MaximumErasureValue.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1695/v2/MaximumErasureValueTest.java` | JUnit 6 tests |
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

* [v1-start-at-every-index](../v1-start-at-every-index/README.md): Start at every index (`O(n²)` time, `O(n)` space)
* [v3-longest-window-without-repetition-by-sum](../v3-longest-window-without-repetition-by-sum/README.md): Longest window without repetition by sum (`O(n)` time, `O(n)` space)
