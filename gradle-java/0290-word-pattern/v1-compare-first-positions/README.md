# 290. Word Pattern — v1: Compare first positions

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/word-pattern/)

## Problem

Given a `pattern` of letters and a string `s` of space-separated words, return `true` if `s` **follows** the pattern: there is a
one-to-one correspondence between pattern letters and words.

**Example 1**
```
Input:  pattern = "abba", s = "dog cat cat dog"
Output: true
```

**Example 2**
```
Input:  pattern = "abba", s = "dog cat cat fish"
Output: false
```

**Example 3**
```
Input:  pattern = "aaaa", s = "dog cat cat dog"
Output: false
```

**Constraints**
* `1 <= pattern.length <= 300`; `1 <= s.length <= 3000`; words are lowercase and separated by single spaces.

## Approach: Compare first positions

> A letter and its word must appear for the first time at the same index.

**Library search.** For each index, compare the first position of the letter in the pattern with the first position of the word in the list. If they always agree, letters and words belong together one to one.

* Time: **O(n²)** — a search for each index.
* Space: **O(n)** — the words.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0290/v1/WordPattern.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0290/v1/WordPatternTest.java` | JUnit 6 tests |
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

* [v2-two-way-mapping](../v2-two-way-mapping/README.md): Two-way mapping (`O(n)` time, `O(n)` space)
