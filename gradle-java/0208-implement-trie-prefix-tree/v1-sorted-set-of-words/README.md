# 208. Implement Trie (Prefix Tree) — v1: Sorted set of words

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/implement-trie-prefix-tree/)

## Problem

Implement a **trie** (prefix tree) of lowercase words:
* `insert(word)`
* `search(word)`: `true` if `word` was inserted
* `startsWith(prefix)`: `true` if some inserted word starts with `prefix`

**Example**
```
insert("apple"); search("apple") → true; search("app") → false;
startsWith("app") → true; insert("app"); search("app") → true
```

**Constraints**
* `1 <= word.length, prefix.length <= 2000`; at most `3 * 10^4` calls.

## Approach: Sorted set of words

> All words with a common prefix stand next to each other.

**Use the order.** A `TreeSet` keeps the words sorted. The first word that is not smaller than the prefix is found with `ceiling`; if any word has the prefix, it is this one.

* Time: **O(L · log n)** — `n` words, comparisons of length `L`.
* Space: **O(total letters)** — all words are stored completely, common beginnings as well.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0208/v1/Trie.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0208/v1/TrieTest.java` | JUnit 6 tests |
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

* [v2-array-of-children-trie](../v2-array-of-children-trie/README.md): Array-of-children trie (`O(L)` time, `O(total letters)` space)
