# 1695. Maximum Erasure Value — v3: Longest window without repetition by sum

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

## Approach: Longest window without repetition by sum

> All numbers are positive, so for every right end the longest valid window has the largest sum.

**Set of the window.** Before adding an element, remove elements on the left until it is no longer in the set.

* Time: **O(n)** — each element is added and removed at most once.
* Space: **O(n)** — the set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1695/v3/MaximumErasureValue.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1695/v3/MaximumErasureValueTest.java` | JUnit 6 tests |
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
* [v2-jump-with-last-positions](../v2-jump-with-last-positions/README.md): Jump with last positions (`O(n)` time, `O(n + V)` space)
