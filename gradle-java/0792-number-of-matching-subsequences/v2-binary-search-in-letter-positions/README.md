# 792. Number of Matching Subsequences — v2: Binary search in letter positions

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

## Approach: Binary search in letter positions

> Store the positions of each letter and jump to the next one after the current place.

**Position lists.** For each letter, the indices in `s` are sorted. For a word, find the first position of the next letter that is larger than the last used one.

* Time: **O(|s| + L log |s|)** — a binary search per letter of the words.
* Space: **O(|s|)** — the positions.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0792/v2/MatchingSubsequences.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0792/v2/MatchingSubsequencesTest.java` | JUnit 6 tests |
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
* [v3-words-waiting-for-a-letter](../v3-words-waiting-for-a-letter/README.md): Words waiting for a letter (`O(|s| + L)` time, `O(w)` space)
