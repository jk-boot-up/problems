# 2101. Detonate the Maximum Bombs — v2: DFS from every bomb

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/detonate-the-maximum-bombs/)

## Problem

`bombs[i] = [x, y, r]`. A detonating bomb sets off every bomb whose centre is within its radius, and those go on in the same way. Return the most bombs that detonate if you start one.

**Example**
```
[[2,1,3],[6,1,4]]                            → 2
[[1,1,5],[10,10,5]]                          → 1
[[1,2,3],[2,3,1],[3,4,2],[4,5,3],[5,6,4]]    → 5
```

**Constraints**
* up to `100` bombs, values up to `10^5`

## Approach: DFS from every bomb

> Draw an edge from a bomb to all bombs in its range and count how many can be reached.

**Directed reachability.** Bomb `a` reaches `b` if `dx² + dy² <= r²` (as `long`, without roots). This need not hold the other way round, so groups of a union find would be wrong. Run a search from each bomb and take the largest number of visited bombs.

* Time: **O(n³)** — `n` searches, each testing all pairs.
* Space: **O(n)** — visited marks and recursion.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2101/v2/DetonateBombs.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2101/v2/DetonateBombsTest.java` | JUnit 6 tests |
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

* [v1-transitive-closure](../v1-transitive-closure/README.md): Transitive closure (`O(n³)` time, `O(n²)` space)
