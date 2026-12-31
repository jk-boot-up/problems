# 886. Possible Bipartition — v1: Colour the graph with BFS

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/possible-bipartition/)

## Problem

Split people 1 to `n` into two groups so that no pair in `dislikes` is in the same group. Return whether this is possible.

**Example**
```
n = 4, dislikes = [[1,2],[1,3],[2,4]] → true
n = 3, dislikes = [[1,2],[1,3],[2,3]] → false
```

**Constraints**
* `1 <= n <= 2000`, up to `10^4` pairs

## Approach: Colour the graph with BFS

> Give neighbours opposite colours; a conflict means it is impossible.

**Two colours.** Start each uncoloured person with colour 1 and give all disliked people the opposite colour, layer by layer. If two connected people get the same colour, there is an odd cycle and no split.

* Time: **O(n + e)** — every person and pair once.
* Space: **O(n + e)** — adjacency lists and queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0886/v1/PossibleBipartition.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0886/v1/PossibleBipartitionTest.java` | JUnit 6 tests |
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

* [v2-union-the-enemies-of-a-person](../v2-union-the-enemies-of-a-person/README.md): Union the enemies of a person (`O(n + e · α(n))` time, `O(n)` space)
