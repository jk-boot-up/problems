# 1461. Check If a String Contains All Binary Codes of Size K — v1: Set of substrings

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-if-a-string-contains-all-binary-codes-of-size-k/)

## Problem

Return whether every binary code of length `k` is a substring of the binary string `s`.

**Example**
```
"00110110", k = 2 → true
"0110", k = 1     → true
"0110", k = 2     → false   (00 is missing)
```

**Constraints**
* `1 <= s.length <= 5 * 10^5`, `1 <= k <= 20`

## Approach: Set of substrings

> Collect all substrings of length k and compare their number with 2^k.

**Hash set.** Only binary codes can occur, so it is enough to count the different ones.

* Time: **O(n · k)** — every substring is cut and hashed.
* Space: **O(2^k · k)** — the stored substrings.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1461/v1/AllBinaryCodes.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1461/v1/AllBinaryCodesTest.java` | JUnit 6 tests |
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

* [v2-rolling-number](../v2-rolling-number/README.md): Rolling number (`O(n + 2^k)` time, `O(2^k)` space)
