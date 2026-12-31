# 2176. Count Equal and Divisible Pairs in an Array — v2: Group by common divisor with k

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Number Theory &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/count-equal-and-divisible-pairs-in-an-array/)

## Problem

Count the pairs `i < j` with `nums[i] == nums[j]` for which `i · j` is divisible by `k`.

**Example**
```
[3,1,2,2,2,1,3], k = 2 → 4
[1,2,3,4], k = 1       → 0
```

**Constraints**
* `1 <= nums.length <= 100`, values and `k` up to `100`

## Approach: Group by common divisor with k

> Whether i · j is divisible by k depends only on gcd(i, k) and gcd(j, k).

**Few classes.** For each value, count the earlier indices by `gcd(i, k)`. The index `j` fits every class `d` with `d · gcd(j, k)` divisible by `k`. The index 0 belongs to the class `k`, since `gcd(0, k) = k`.

* Time: **O(n · k)** — up to `k` classes per index; only divisors of `k` are non-empty.
* Space: **O(v · k)** — the counters for `v` different values.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2176/v2/EqualDivisiblePairs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2176/v2/EqualDivisiblePairsTest.java` | JUnit 6 tests |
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

* [v1-test-all-pairs](../v1-test-all-pairs/README.md): Test all pairs (`O(n²)` time, `O(1)` space)
