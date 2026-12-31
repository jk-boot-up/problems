# 1202. Smallest String With Swaps — v2: Union positions, sort each group

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/smallest-string-with-swaps/)

## Problem

`pairs[i] = [a, b]` allows swapping the characters at positions `a` and `b`, any number of times. Return the smallest string (alphabetically) that can be reached.

**Example**
```
"dcab", [[0,3],[1,2]]       → "bacd"
"dcab", [[0,3],[1,2],[0,2]] → "abcd"
"cba",  [[0,1],[1,2]]       → "abc"
```

**Constraints**
* up to `10^5` characters and pairs

## Approach: Union positions, sort each group

> Positions connected by swaps can hold their letters in any order, so sort them.

**Groups of positions.** Union the two positions of every pair. Inside a group every order is possible, so give the smallest letter to the first position. One min-heap of letters per group is enough: walk over the string and take the next letter from the group of each position.

* Time: **O(n log n + p · α(n))** — heaps of letters and `p` unions.
* Space: **O(n)** — parents and heaps.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1202/v2/SmallestStringWithSwaps.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1202/v2/SmallestStringWithSwapsTest.java` | JUnit 6 tests |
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

* [v1-dfs-groups-and-sorting](../v1-dfs-groups-and-sorting/README.md): DFS groups and sorting (`O(n log n + p)` time, `O(n + p)` space)
