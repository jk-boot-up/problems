# 3005. Count Elements With Maximum Frequency — v1: Count first, then add

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-elements-with-maximum-frequency/)

## Problem

Return the sum of the frequencies of all values that have the highest frequency in `nums`.

**Example**
```
[1,2,2,3,1,4] → 4   (1 and 2 occur twice each)
[1,2,3,4,5]   → 5
```

**Constraints**
* `1 <= nums.length <= 100`, `1 <= nums[i] <= 100`

## Approach: Count first, then add

> Build the counts, find the largest, and add up all equal ones.

**Two passes.** The hash map holds the counts. A pass over the counts finds the maximum, another one adds the counts that equal it.

* Time: **O(n)** — counting and two passes.
* Space: **O(n)** — the map.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3005/v1/MaxFrequencyElements.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3005/v1/MaxFrequencyElementsTest.java` | JUnit 6 tests |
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

* [v2-update-the-total-while-counting](../v2-update-the-total-while-counting/README.md): Update the total while counting (`O(n)` time, `O(1)` space)
