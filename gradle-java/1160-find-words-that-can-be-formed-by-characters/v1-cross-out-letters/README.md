# 1160. Find Words That Can Be Formed by Characters — v1: Cross out letters

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-words-that-can-be-formed-by-characters/)

## Problem

A word is good if it can be written with the letters of `chars`, using each at most once per word. Return the sum of the lengths of all good words.

**Example**
```
["cat","bt","hat","tree"], "atach"                → 6
["hello","world","leetcode"], "welldonehoneyr"    → 10
```

**Constraints**
* up to `1000` words with up to `100` letters

## Approach: Cross out letters

> Take the letters of each word out of a copy of chars, one after the other.

**Direct simulation.** For each letter, search it in the remaining supply and delete it. If it is not found, the word is not good.

* Time: **O(n · m)** — a search in `chars` (length `m`) for each of `n` letters.
* Space: **O(m)** — the copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1160/v1/WordsFromCharacters.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1160/v1/WordsFromCharactersTest.java` | JUnit 6 tests |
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

* [v2-compare-letter-counts](../v2-compare-letter-counts/README.md): Compare letter counts (`O(n)` time, `O(1)` space)
