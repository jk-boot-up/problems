# 819. Most Common Word — v1: Compare all words

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Hashmap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/most-common-word/)

## Problem

Return the most frequent word of `paragraph` that is not in `banned`, in lower case. Upper and lower case do not matter, and punctuation separates words. The answer is unique.

**Example**
```
"Bob hit a ball, the hit BALL flew far after it was hit.", banned = ["hit"] → "ball"
"a.", banned = []                                                           → "a"
```

**Constraints**
* `1 <= paragraph.length <= 1000`; symbols are `!?',;.` and space

## Approach: Compare all words

> Split the text and count each word with a loop over all words.

**No map.** For every word that is not banned, count equal words in the list and keep the best.

* Time: **O(w² · l)** — `w` words of length `l`, all pairs compared.
* Space: **O(n)** — the list of words.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0819/v1/MostCommonWord.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0819/v1/MostCommonWordTest.java` | JUnit 6 tests |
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

* [v2-count-while-reading](../v2-count-while-reading/README.md): Count while reading (`O(n + b)` time, `O(n + b)` space)
