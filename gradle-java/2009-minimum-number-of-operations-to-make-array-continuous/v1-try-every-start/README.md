# 2009. Minimum Number of Operations to Make Array Continuous — v1: Try every start

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-number-of-operations-to-make-array-continuous/)

## Problem

In one operation, replace any element by any integer. `nums` is continuous if all elements are different and `max - min == n - 1`. Return the fewest operations.

**Example**
```
[4,2,5,3]        → 0
[1,2,3,5,6]      → 1
[1,10,100,1000]  → 3
```

**Constraints**
* `1 <= nums.length <= 10^5`

## Approach: Try every start

> For each value as the smallest, count the different values in its block.

**Brute force.** Put the values into a set. For each different value `x`, count how many others lie in `[x, x + n - 1]`.

* Time: **O(n²)** — all pairs of values.
* Space: **O(n)** — the set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2009/v1/MakeArrayContinuous.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2009/v1/MakeArrayContinuousTest.java` | JUnit 6 tests |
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

* [v2-keep-as-many-values-as-possible](../v2-keep-as-many-values-as-possible/README.md): Keep as many values as possible (`O(n log n)` time, `O(1)` space)
