# 3043. Find the Length of the Longest Common Prefix — v1: Set of all prefixes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-the-length-of-the-longest-common-prefix/)

## Problem

Return the length of the longest common prefix (in digits) between any number of `arr1` and any number of `arr2`, or 0 if there is none.

**Example**
```
arr1 = [1,10,100], arr2 = [1000]  → 3
arr1 = [1,2,3],    arr2 = [4,4,4] → 0
```

**Constraints**
* up to `5 * 10^4` numbers in each array, values up to `10^8`

## Approach: Set of all prefixes

> Store every prefix of the first array in a hash set and shorten each number of the second until it is found.

**Chop digits.** Dividing by 10 removes the last digit, so all prefixes of a number are easy to list. Add those of `arr1` to a set. For each number of `arr2`, divide until the
remaining number is in the set; its digit count is a candidate.

* Time: **O((m + n) · D)** — `D` digits per number.
* Space: **O(m · D)** — the set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3043/v1/LongestCommonPrefixOfNumbers.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3043/v1/LongestCommonPrefixOfNumbersTest.java` | JUnit 6 tests |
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

* [v2-trie-of-digits](../v2-trie-of-digits/README.md): Trie of digits (`O((m + n) · D)` time, `O(m · D)` space)
