# 1092. Shortest Common Supersequence — v2: Common letters once

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-common-supersequence/)

## Problem

Return a shortest string that has both `str1` and `str2` as subsequences. Any one is accepted.

**Example**
```
"abac", "cab"          → "cabac"
"aaaaaaaa", "aaaaaaaa" → "aaaaaaaa"
```

**Constraints**
* up to `1000` letters each

## Approach: Common letters once

> Fill the table of longest common subsequences and walk back through it.

**LCS and reconstruction.** Letters of a longest common subsequence are written once, all others separately. Walk back from the lower right corner: on equal letters, write one and go diagonally; otherwise, go to the larger neighbour and write the letter that is left behind. At a border, the rest of the other string follows.

* Time: **O(n · m)** — the table; the way back takes `n + m` steps.
* Space: **O(n · m)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1092/v2/ShortestSupersequence.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1092/v2/ShortestSupersequenceTest.java` | JUnit 6 tests |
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

* [v1-store-the-strings-themselves](../v1-store-the-strings-themselves/README.md): Store the strings themselves (`O(n · m · (n + m))` time, `O(m · (n + m))` space)
