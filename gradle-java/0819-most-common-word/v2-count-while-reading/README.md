# 819. Most Common Word — v2: Count while reading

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

## Approach: Count while reading

> Read letter by letter; at the end of each word, count it unless it is banned.

**One pass.** Collect lower-case letters in a buffer. Any other character (or the end) finishes a word: look it up in the set of banned words, count it in a hash map and compare with the best count so far.

* Time: **O(n + b)** — text length plus the length of the banned words.
* Space: **O(n + b)** — map and set.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0819/v2/MostCommonWord.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0819/v2/MostCommonWordTest.java` | JUnit 6 tests |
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

* [v1-compare-all-words](../v1-compare-all-words/README.md): Compare all words (`O(w² · l)` time, `O(n)` space)
