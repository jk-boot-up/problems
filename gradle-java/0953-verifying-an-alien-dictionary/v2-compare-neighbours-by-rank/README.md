# 953. Verifying an Alien Dictionary — v2: Compare neighbours by rank

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/verifying-an-alien-dictionary/)

## Problem

Return whether `words` are sorted according to the alphabet `order`. A word that is the beginning of another one comes first.

**Example**
```
["hello","leetcode"], "hlabcdefgijkmnopqrstuvwxyz"   → true
["word","world","row"], "worldabcefghijkmnpqstuvxyz" → false
["apple","app"], normal alphabet                     → false
```

**Constraints**
* up to `100` words with up to `20` letters

## Approach: Compare neighbours by rank

> Store the place of each letter in the alien alphabet and compare each word with the next.

**First difference decides.** `rank[c]` is the position of letter `c`. For two neighbouring words, find the first index where they differ and compare the ranks. If there is none, the first word must not be longer. Neighbours are enough because the order is transitive.

* Time: **O(n)** — `n` is the total number of letters.
* Space: **O(1)** — 26 ranks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0953/v2/AlienDictionary.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0953/v2/AlienDictionaryTest.java` | JUnit 6 tests |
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

* [v1-translate-and-compare](../v1-translate-and-compare/README.md): Translate and compare (`O(n)` time, `O(n)` space)
