# 1590. Make Sum Divisible by P — v2: Last position of each remainder

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Prefix Sum &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/make-sum-divisible-by-p/)

## Problem

Remove the shortest subarray (possibly empty, but not the whole array) so that the sum of the rest is divisible by `p`. Return its length or -1.

**Example**
```
[3,1,4,2], p = 6 → 1   (remove 4)
[6,3,5,2], p = 9 → 2   (remove 5, 2)
[1,2,3], p = 3   → 0
```

**Constraints**
* `1 <= nums.length <= 10^5`, `1 <= p <= 10^9`

## Approach: Last position of each remainder

> The removed part must have the same remainder as the whole sum.

**Prefix remainders.** Let `r` be the remainder of the total. If the prefix up to the end of the removed part has the remainder `x`, the prefix before it must have `(x - r) mod p`. A map stores the last position of every remainder; the latest gives the shortest part.

* Time: **O(n)** — one pass with a map lookup.
* Space: **O(n)** — up to `n` remainders.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1590/v2/SumDivisibleByP.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1590/v2/SumDivisibleByPTest.java` | JUnit 6 tests |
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

* [v1-try-all-parts-by-length](../v1-try-all-parts-by-length/README.md): Try all parts by length (`O(n²)` time, `O(1)` space)
