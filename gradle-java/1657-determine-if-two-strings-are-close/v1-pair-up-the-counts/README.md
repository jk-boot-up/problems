# 1657. Determine if Two Strings Are Close — v1: Pair up the counts

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Arrays & Hashing &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/determine-if-two-strings-are-close/)

## Problem

Two strings are **close** if one can become the other using (1) swaps of any two characters and (2) transforming every occurrence of one
existing letter into another existing letter and vice versa. Return `true` if `word1` and `word2` are close.

**Example**
```
"abc", "bca" → true,   "a", "aa" → false,   "cabbba", "abbccc" → true
```

**Constraints**
* `1 <= length <= 10^5`; lowercase letters.

## Approach: Pair up the counts

> Search for each count of the first word an equal, free count of the second one.

**Direct comparison.** The first operation makes the order of the letters unimportant, the second one lets counts change their letters. So the same letters must occur, and each count needs a partner. With 26 letters, the nested search is constant work.

* Time: **O(n)** — counting; pairing takes at most 26 · 26 steps.
* Space: **O(1)** — two arrays with 26 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1657/v1/CloseStrings.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1657/v1/CloseStringsTest.java` | JUnit 6 tests |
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

* [v2-letter-set-sorted-counts](../v2-letter-set-sorted-counts/README.md): Letter set + sorted counts (`O(n)` time, `O(1)` space)
