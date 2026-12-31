# 2672. Number of Adjacent Elements With the Same Color — v2: Update only the two neighbours

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Array &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-adjacent-elements-with-the-same-color/)

## Problem

`n` elements start uncoloured (0). Each query `[index, color]` colours one element. Return after each query how many neighbouring pairs have the same colour, not counting uncoloured elements.

**Example**
```
n = 4, queries = [[0,2],[1,2],[3,1],[1,1],[2,1]] → [0,1,1,0,2]
n = 1, queries = [[0,100000]]                    → [0]
```

**Constraints**
* up to `10^5` elements and queries

## Approach: Update only the two neighbours

> A query changes at most two pairs: subtract the old matches and add the new ones.

**Keep a running count.** Only the pairs with the left and the right neighbour can change. If the element had a colour, subtract the pairs that matched it; then set the new colour and add the pairs that match now.

* Time: **O(n + q)** — constant work for each of `q` queries.
* Space: **O(n)** — the colours.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2672/v2/AdjacentSameColor.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2672/v2/AdjacentSameColorTest.java` | JUnit 6 tests |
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

* [v1-count-again-after-each-query](../v1-count-again-after-each-query/README.md): Count again after each query (`O(n · q)` time, `O(n)` space)
