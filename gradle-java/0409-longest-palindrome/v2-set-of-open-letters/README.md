# 409. Longest Palindrome — v2: Set of open letters

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-palindrome/)

## Problem

Given a string of upper- and lower-case letters, return the length of the longest palindrome that can be **built** from those letters.
Letters are case-sensitive (`"Aa"` is not a palindrome).

**Example**
```
"abccccdd" → 7   ("dccaccd")
"a"        → 1
```

**Constraints**
* `1 <= s.length <= 2000`

## Approach: Set of open letters

> Every second occurrence completes a pair.

**Pairs directly.** A letter waits in the set until the same letter comes again; then both are used, one on each side. One letter that is still waiting can stand in the middle.

* Time: **O(n)** — one set access per letter.
* Space: **O(1)** — at most 52 different letters.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0409/v2/LongestPalindrome.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0409/v2/LongestPalindromeTest.java` | JUnit 6 tests |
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

* [v1-count-letters](../v1-count-letters/README.md): Count letters (`O(n)` time, `O(1)` space)
