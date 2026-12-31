# 1408. String Matching in an Array — v2: Trie of all suffixes

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Trie &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/string-matching-in-an-array/)

## Problem

Return all strings in `words` that are a substring of another word, in any order. All words are different.

**Example**
```
["mass","as","hero","superhero"] → ["as","hero"]
["leetcode","et","code"]         → ["et","code"]
["blue","green","bu"]            → []
```

**Constraints**
* up to `100` words with up to `30` letters

## Approach: Trie of all suffixes

> Every substring is the beginning of a suffix; count how many suffixes pass each node.

**Suffix trie.** Insert every suffix of every word and count the visits per node. A word occurs in itself once, so if the node at its end has more than one visit, there is another occurrence. A word cannot occur twice in itself at full length, so this one lies in another word.

* Time: **O(n · L²)** — `L` is the length of a word; it has `L` suffixes.
* Space: **O(n · L²)** — the nodes.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1408/v2/WordsInWords.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1408/v2/WordsInWordsTest.java` | JUnit 6 tests |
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

* [v1-compare-all-pairs](../v1-compare-all-pairs/README.md): Compare all pairs (`O(n² · L²)` time, `O(1)` space)
