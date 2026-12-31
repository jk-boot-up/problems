# 1048. Longest String Chain — v1: Compare every pair of words

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/longest-string-chain/)

## Problem

`wordA` is a predecessor of `wordB` if inserting exactly one letter somewhere in `wordA` gives `wordB`. Return the length of the longest chain of words in
which each is a predecessor of the next.

**Example**
```
["a","b","ba","bca","bda","bdca"]      → 4   (a, ba, bda, bdca)
["xbc","pcxbcf","xb","cxbc","pcxbc"]   → 5
["abcd","dbqca"]                       → 1
```

**Constraints**
* up to `1000` words of length up to `16`

## Approach: Compare every pair of words

> Sort by length and check for each pair with two pointers whether one is the other plus a letter.

**Pairwise DP.** `dp[i] = 1 + max(dp[j])` over earlier words `j` that are one letter shorter and a subsequence of word `i`.

* Time: **O(n² · L)** — a two-pointer check per pair.
* Space: **O(n)** — one value per word.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1048/v1/LongestStringChain.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1048/v1/LongestStringChainTest.java` | JUnit 6 tests |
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

* [v2-dp-with-a-hash-map-of-words](../v2-dp-with-a-hash-map-of-words/README.md): DP with a hash map of words (`O(n log n + n · L²)` time, `O(n · L)` space)
