# 211. Design Add and Search Words Data Structure — v1: Words by length

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-add-and-search-words-data-structure/)

## Problem

Design `WordDictionary`:
* `addWord(word)`: add a lowercase word;
* `search(word)`: `true` if any added word matches, where `.` matches **any one letter**.

**Example**
```
addWord("bad"); addWord("dad"); addWord("mad");
search("pad") → false; search("bad") → true; search(".ad") → true; search("b..") → true
```

**Constraints**
* `1 <= word.length <= 25`; at most 2 dots per search; at most `10^4` calls.

## Approach: Words by length

> Compare the pattern with all words of the same length.

**Groups.** A point stands for exactly one letter, so only words with equal length can match. They stand in one list, which is scanned letter by letter.

* Time: **O(k · L)** — for `search` with `k` words of length `L`; `addWord` takes O(L).
* Space: **O(total letters)** — all words.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0211/v1/WordDictionary.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0211/v1/WordDictionaryTest.java` | JUnit 6 tests |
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

* [v2-trie-with-wildcard-dfs](../v2-trie-with-wildcard-dfs/README.md): Trie with wildcard DFS (`O(L)` time, `O(total letters)` space)
