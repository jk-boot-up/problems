# 126. Word Ladder II — v1: BFS over whole paths

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Graph BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/word-ladder-ii/)

## Problem

Return **all** shortest transformation sequences from `beginWord` to `endWord`, changing one letter at a time, where every word after the first must be in `wordList`.

**Example**
```
hit → cog, [hot,dot,dog,lot,log,cog] → [[hit,hot,dot,dog,cog],[hit,hot,lot,log,cog]]
hit → cog, [hot,dot,dog,lot,log]     → []
```

**Constraints**
* word length up to `5`, up to `500` distinct words

## Approach: BFS over whole paths

> Keep complete paths in the queue; the first level that reaches the end word holds all answers.

**Queue of paths.** Extend every path of the current level by each unused neighbour. Words are removed only after a level is finished, so several paths may share a
word on the same level. Stop after the level in which `endWord` appears.

* Time: **O(P · N · L)** — `P` partial paths may be exponential in the worst case.
* Space: **O(P · N)** — all partial paths are stored.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0126/v1/WordLadderII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0126/v1/WordLadderIITest.java` | JUnit 6 tests |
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

* [v2-bfs-distances-then-backtrack](../v2-bfs-distances-then-backtrack/README.md): BFS distances, then backtrack (`O(N · L · 26 + P)` time, `O(N · L)` space)
