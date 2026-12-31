# 421. Maximum XOR of Two Numbers in an Array — v2: Bit by bit with a set

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/maximum-xor-of-two-numbers-in-an-array/)

## Problem

Return the largest value of `nums[i] XOR nums[j]` with `0 <= i <= j < n`.

**Example**
```
[3,10,5,25,2,8]                         → 28   (5 XOR 25)
[14,70,53,83,49,91,36,80,92,51,66,70]   → 127
```

**Constraints**
* `1 <= n <= 2 * 10^5`, `0 <= nums[i] <= 2^31 - 1`

## Approach: Bit by bit with a set

> Try to set each bit of the answer, from the highest to the lowest.

**Greedy with prefixes.** Assume the next bit can be 1. For this, two number prefixes `p` and `q` with `p XOR q = candidate` must exist, which means that `p XOR candidate` is in the set of prefixes. If not, the bit stays 0.

* Time: **O(31 · n)** — one set per bit.
* Space: **O(n)** — the prefixes of one round.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0421/v2/MaximumXor.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0421/v2/MaximumXorTest.java` | JUnit 6 tests |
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

* [v1-compare-all-pairs](../v1-compare-all-pairs/README.md): Compare all pairs (`O(n²)` time, `O(1)` space)
* [v3-walk-against-the-bits](../v3-walk-against-the-bits/README.md): Walk against the bits (`O(31 · n)` time, `O(31 · n)` space)
