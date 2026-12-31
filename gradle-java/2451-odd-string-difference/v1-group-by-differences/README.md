# 2451. Odd String Difference — v1: Group by differences

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/odd-string-difference/)

## Problem

All words have equal length. The differences between neighbouring letters are the same for all words except one. Return this word.

**Example**
```
["adc","wzy","abc"]       → "abc"
["aaa","bob","ccc","ddd"] → "bob"
```

**Constraints**
* `3 <= words.length <= 100`, words of `2` to `20` letters

## Approach: Group by differences

> Write the differences as a text key and look for the key that occurs once.

**Hash map.** The map stores the last index and the count for each key. The key with count 1 belongs to the answer.

* Time: **O(n · m)** — one key per word.
* Space: **O(m)** — only two different keys, of length `m`.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2451/v1/OddString.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2451/v1/OddStringTest.java` | JUnit 6 tests |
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

* [v2-the-first-three-decide](../v2-the-first-three-decide/README.md): The first three decide (`O(n · m)` time, `O(1)` space)
