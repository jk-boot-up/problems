# 1760. Minimum Limit of Balls in a Bag — v2: Search the largest bag size

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-limit-of-balls-in-a-bag/)

## Problem

One operation divides a bag of balls into two non-empty bags. With at most `maxOperations`, return the smallest possible size of the largest bag.

**Example**
```
[9], maxOperations = 2       → 3
[2,4,8,2], maxOperations = 4 → 2
```

**Constraints**
* `1 <= nums.length <= 10^5`, values up to `10^9`

## Approach: Search the largest bag size

> For a limit, the number of splits is easy to count; find the smallest limit that is affordable.

**Binary search on the answer.** To bring a bag of `x` balls to at most `limit`, it must become `⌈x / limit⌉` bags, which takes `(x - 1) / limit` operations. A larger limit needs no more operations, so the smallest feasible one can be searched.

* Time: **O(n log V)** — `V` is the largest bag.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1760/v2/MinimumBagLimit.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1760/v2/MinimumBagLimitTest.java` | JUnit 6 tests |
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

* [v1-split-the-bag-with-the-largest-parts](../v1-split-the-bag-with-the-largest-parts/README.md): Split the bag with the largest parts (`O((n + k) log n)` time, `O(n)` space)
