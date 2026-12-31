# 229. Majority Element II — v1: Count all numbers

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/majority-element-ii/)

## Problem

Return all values that appear **more than ⌊n/3⌋ times** in `nums`, in any order.

**Example**
```
[3,2,3] → [3],   [1] → [1],   [1,2] → [1,2]
```

**Constraints**
* `1 <= nums.length <= 5 * 10^4`

**Follow-up:** O(n) time and O(1) space.

## Approach: Count all numbers

> A map of counters shows which numbers occur more than n / 3 times.

**Hash map.** At most two numbers can occur that often. When a counter passes the limit for the first time, add the number to the result.

* Time: **O(n)** — one map access per number.
* Space: **O(n)** — the counters.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0229/v1/MajorityElementII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0229/v1/MajorityElementIITest.java` | JUnit 6 tests |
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

* [v2-two-candidate-voting](../v2-two-candidate-voting/README.md): Two-candidate voting (`O(n)` time, `O(1)` space)
