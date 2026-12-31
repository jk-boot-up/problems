# 1967. Number of Strings That Appear as Substrings in Word — v1: Search each pattern

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-strings-that-appear-as-substrings-in-word/)

## Problem

Return how many of the strings in `patterns` occur as a substring of `word`; equal patterns count separately.

**Example**
```
["a","abc","bc","d"], "abc"   → 3
["a","b","c"], "aaaaabbbbb"   → 2
["a","a","a"], "ab"           → 3
```

**Constraints**
* up to `100` patterns, all strings up to `100` letters

## Approach: Search each pattern

> Call contains for every pattern.

**Library search.** For short strings, this is the best practical answer.

* Time: **O(p · |word| · m)** — `p` patterns of length up to `m`, in the worst case.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1967/v1/CountPatternsInWord.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1967/v1/CountPatternsInWordTest.java` | JUnit 6 tests |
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

* [v2-aho-corasick-automaton](../v2-aho-corasick-automaton/README.md): Aho-Corasick automaton (`O(L + |word|)` time, `O(L)` space)
