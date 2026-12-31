# 961. N-Repeated Element in Size 2N Array — v1: Hash set

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/n-repeated-element-in-size-2n-array/)

## Problem

`nums` has `2n` elements and `n + 1` different values; one value occurs `n` times. Return it.

**Example**
```
[1,2,3,3]         → 3
[2,1,2,5,3,2]     → 2
[5,1,5,2,5,3,5,4] → 5
```

**Constraints**
* `2 <= n <= 5000`

## Approach: Hash set

> The first value seen twice is the answer.

**Remember values.** All other values occur once, so any repetition is enough.

* Time: **O(n)** — expected.
* Space: **O(n)** — the set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0961/v1/RepeatedNTimes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0961/v1/RepeatedNTimesTest.java` | JUnit 6 tests |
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

* [v2-two-equal-elements-within-four-places](../v2-two-equal-elements-within-four-places/README.md): Two equal elements within four places (`O(n)` time, `O(1)` space)
