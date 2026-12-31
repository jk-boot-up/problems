# 421. Maximum XOR of Two Numbers in an Array — v3: Walk against the bits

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

## Approach: Walk against the bits

> In a binary trie, choose the opposite bit at each level whenever it exists.

**Trie of bits.** Insert each number from its highest bit on. The best partner is found by going to the child with the opposite bit at each level: a higher bit in the XOR is worth more than all lower ones together. Only if this child is missing, take the equal bit.

* Time: **O(31 · n)** — 31 levels to insert and to search.
* Space: **O(31 · n)** — up to 31 nodes per number.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0421/v3/MaximumXor.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0421/v3/MaximumXorTest.java` | JUnit 6 tests |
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
* [v2-bit-by-bit-with-a-set](../v2-bit-by-bit-with-a-set/README.md): Bit by bit with a set (`O(31 · n)` time, `O(n)` space)
