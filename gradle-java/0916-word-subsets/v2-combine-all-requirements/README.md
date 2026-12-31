# 916. Word Subsets — v2: Combine all requirements

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/word-subsets/)

## Problem

`b` is a subset of `a` if every letter occurs in `a` at least as often as in `b`. Return all words of `words1` for which every word of `words2` is a subset.

**Example**
```
["amazon","apple","facebook","google","leetcode"], ["e","o"]   → ["facebook","google","leetcode"]
["amazon","apple","facebook","google","leetcode"], ["lc","eo"] → ["leetcode"]
```

**Constraints**
* up to `10^4` words with up to `10` letters each

## Approach: Combine all requirements

> Being a superset of every word is the same as being a superset of the letterwise maximum.

**Maximum per letter.** If one word needs two `c` and another one needs one `c`, then two are enough for both. So compute the largest demand for each letter over all words in `words2`, and compare each word of `words1` only with it.

* Time: **O(L)** — total length of all words, plus 26 comparisons per word.
* Space: **O(1)** — 26 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0916/v2/UniversalWords.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0916/v2/UniversalWordsTest.java` | JUnit 6 tests |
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

* [v1-test-every-pair](../v1-test-every-pair/README.md): Test every pair (`O(n · m · 26)` time, `O(1)` space)
