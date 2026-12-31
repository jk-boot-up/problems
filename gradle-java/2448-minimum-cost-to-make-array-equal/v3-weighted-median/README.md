# 2448. Minimum Cost to Make Array Equal — v3: Weighted median

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-cost-to-make-array-equal/)

## Problem

Raising or lowering `nums[i]` by 1 costs `cost[i]`. Return the smallest total cost that makes all elements equal.

**Example**
```
nums = [1,3,5,2], cost = [2,3,1,14] → 8   (all become 2)
nums = [2,2,2,2,2], cost = [4,2,8,1,3] → 0
```

**Constraints**
* `1 <= n <= 10^5`, values up to `10^6`

## Approach: Weighted median

> The total cost is smallest at the median when each value counts as often as its cost.

**Weighted median.** Moving the target up by 1 costs the weights on its left and saves the weights on its right. It pays off while the left side weighs less than half. So sort by value and stop at the first one where the running weight reaches half of the total.

* Time: **O(n log n)** — sorting.
* Space: **O(n)** — the order.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2448/v3/MinCostToEqualize.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2448/v3/MinCostToEqualizeTest.java` | JUnit 6 tests |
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

* [v1-try-every-value-as-target](../v1-try-every-value-as-target/README.md): Try every value as target (`O(n²)` time, `O(1)` space)
* [v2-binary-search-on-the-slope](../v2-binary-search-on-the-slope/README.md): Binary search on the slope (`O(n log V)` time, `O(1)` space)
