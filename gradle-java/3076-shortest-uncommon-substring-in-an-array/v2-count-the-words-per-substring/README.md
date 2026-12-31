# 3076. Shortest Uncommon Substring in an Array — v2: Count the words per substring

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Hash Map &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-uncommon-substring-in-an-array/)

## Problem

For each string of `arr`, return its shortest substring that occurs in no other string of the array. For equal lengths, take the lexicographically smallest one; if there is none, return `""`.

**Example**
```
["cab","ad","bad","c"] → ["ab","","ba",""]
["abc","bcd","abcd"]   → ["","","abcd"]
```

**Constraints**
* up to `100` strings with up to `20` letters

## Approach: Count the words per substring

> A substring is uncommon if exactly one word contains it.

**Two passes.** First, count for every substring in how many different words it occurs; a set per word avoids counting it twice. Then go through the substrings of each word by length. If the count is 1, the substring belongs only to this word.

* Time: **O(n · L³)** — each word has about `L²` substrings with up to `L` letters.
* Space: **O(n · L³)** — the stored substrings.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p3076/v2/UncommonSubstring.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p3076/v2/UncommonSubstringTest.java` | JUnit 6 tests |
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

* [v1-search-in-all-other-words](../v1-search-in-all-other-words/README.md): Search in all other words (`O(n² · L⁴)` time, `O(L)` space)
