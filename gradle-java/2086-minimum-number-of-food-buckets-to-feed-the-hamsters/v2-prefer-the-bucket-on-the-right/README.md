# 2086. Minimum Number of Food Buckets to Feed the Hamsters — v2: Prefer the bucket on the right

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-food-buckets-to-feed-the-hamsters/)

## Problem

In a row, `H` is a hamster and `.` an empty place where a food bucket may stand. A hamster is fed if a bucket stands directly next to it. Return the fewest buckets that feed all, or -1.

**Example**
```
"H..H"  → 2
".H.H." → 1
".HHH." → -1
```

**Constraints**
* `1 <= hamsters.length <= 10^5`

## Approach: Prefer the bucket on the right

> From left to right, a hungry hamster gets its bucket on the right, where the next one can share it.

**Share with the next hamster.** A bucket to the right of a hamster at `i` also feeds a hamster at `i + 2`, so after placing it, those three places are done. If the right side is not empty, the left side must be used; if that is not empty either, it is impossible.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2086/v2/HamsterFoodBuckets.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2086/v2/HamsterFoodBucketsTest.java` | JUnit 6 tests |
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

* [v1-count-patterns](../v1-count-patterns/README.md): Count patterns (`O(n)` time, `O(n)` space)
