# 3020. Find the Maximum Number of Elements in Subset — v2: Follow the squares

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-maximum-number-of-elements-in-subset/)

## Problem

Choose a subset that can be arranged as `x, x², x⁴, …, x^k, …, x⁴, x², x`: the middle occurs once, all others twice. Return its largest size.

**Example**
```
[5,4,1,2,2] → 3   (2, 4, 2)
[1,3,2,4]   → 1
```

**Constraints**
* `2 <= n <= 10^5`, numbers up to `10^9`

## Approach: Follow the squares

> Begin with each number and go from square to square as long as there are two of each.

**Counts.** Starting from `x`, two copies are needed to go on to `x²`. Squares grow so fast that at most five steps are possible. At the end, one copy is enough for the middle; if there is none, the last pair gives back one. The number 1 is its own square: take an odd number of ones.

* Time: **O(n)** — at most five steps for each different number.
* Space: **O(n)** — the map.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3020/v2/SquarePattern.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3020/v2/SquarePatternTest.java` | JUnit 6 tests |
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

* [v1-count-by-scanning](../v1-count-by-scanning/README.md): Count by scanning (`O(n²)` time, `O(1)` space)
