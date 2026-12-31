# 697. Degree of an Array — v2: First index and count per value

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/degree-of-an-array/)

## Problem

The degree of an array is the highest number of times any value occurs. Return the length of the shortest contiguous subarray of `nums` with the same degree as `nums`.

**Example**
```
[1,2,2,3,1]      → 2
[1,2,2,3,1,4,2]  → 6
```

**Constraints**
* `1 <= nums.length <= 50000`, `0 <= nums[i] < 50000`

## Approach: First index and count per value

> The shortest subarray with the full degree runs from the first to the last copy of a most frequent value.

**First to last copy.** A subarray with the same degree must hold every copy of one of the most frequent values, so its shortest form starts at the first copy and ends at the last. Record the first index and count while
scanning; whenever a value sets a new highest count, or ties it with a shorter span, update the answer.

* Time: **O(n)** — one pass.
* Space: **O(n)** — two maps.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0697/v2/DegreeOfArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0697/v2/DegreeOfArrayTest.java` | JUnit 6 tests |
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

* [v1-measure-every-subarray](../v1-measure-every-subarray/README.md): Measure every subarray (`O(n²)` time, `O(n)` space)
