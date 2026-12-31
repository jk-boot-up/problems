# 792. Number of Matching Subsequences — v3: Words waiting for a letter

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-matching-subsequences/)

## Problem

Return how many of the `words` are subsequences of `s`.

**Example**
```
"abcde", ["a","bb","acd","ace"]                          → 3
"dsahjpjauf", ["ahjpjau","ja","ahbwzgqnuk","tnmlanowax"] → 2
```

**Constraints**
* `s.length <= 5 * 10^4`, up to `5000` words with up to `50` letters

## Approach: Words waiting for a letter

> Read s once; each word waits in the bucket of its next needed letter.

**Buckets.** Each word sits in the bucket of the letter it needs next. Reading a letter of `s` empties its bucket: every word there moves on to the bucket of its following letter, or is finished. No word looks at letters it does not need.

* Time: **O(|s| + L)** — `L` is the total length of all words.
* Space: **O(w)** — one entry per word.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0792/v3/MatchingSubsequences.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0792/v3/MatchingSubsequencesTest.java` | JUnit 6 tests |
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

* [v1-scan-s-for-each-word](../v1-scan-s-for-each-word/README.md): Scan s for each word (`O(w · |s|)` time, `O(1)` space)
* [v2-binary-search-in-letter-positions](../v2-binary-search-in-letter-positions/README.md): Binary search in letter positions (`O(|s| + L log |s|)` time, `O(|s|)` space)
