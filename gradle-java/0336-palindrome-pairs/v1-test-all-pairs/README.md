# 336. Palindrome Pairs — v1: Test all pairs

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/palindrome-pairs/)

## Problem

Return all pairs `[i, j]`, `i != j`, for which `words[i] + words[j]` is a palindrome. All words are different.

**Example**
```
["abcd","dcba","lls","s","sssll"] → [[0,1],[1,0],[3,2],[2,4]]
["bat","tab","cat"]               → [[0,1],[1,0]]
["a",""]                          → [[0,1],[1,0]]
```

**Constraints**
* up to `5000` words with up to `300` letters

## Approach: Test all pairs

> Join each pair and check whether the result is a palindrome.

**Brute force.** Compare letters from both ends of the joined word without building it.

* Time: **O(w² · l)** — all pairs, each checked in O(l).
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0336/v1/PalindromePairs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0336/v1/PalindromePairsTest.java` | JUnit 6 tests |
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

* [v2-split-each-word-and-look-up-the-reverse](../v2-split-each-word-and-look-up-the-reverse/README.md): Split each word and look up the reverse (`O(w · l²)` time, `O(w · l)` space)
