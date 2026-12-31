# 851. Loud and Rich — v1: Topological order

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Graph DFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/loud-and-rich/)

## Problem

`richer[i] = [a, b]` means person `a` has more money than `b`; `quiet[x]` is how loud `x` is (small is quiet, all values differ). For each person `x`, return the quietest person among all who certainly have at least as much money as `x`.

**Example**
```
richer = [[1,0],[2,1],[3,1],[3,7],[4,3],[5,3],[6,3]], quiet = [3,2,5,4,6,1,7,0] → [5,5,2,5,4,5,6,7]
```

**Constraints**
* `1 <= n <= 500`, no contradictions

## Approach: Topological order

> Start with the people nobody is richer than and pass the best answer down.

**Push answers to poorer people.** Process everyone after all richer people are done. Each finished person offers their answer to everybody directly poorer.

* Time: **O(n + e)** — each person and relation once.
* Space: **O(n + e)** — neighbour lists and queue.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0851/v1/LoudAndRich.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0851/v1/LoudAndRichTest.java` | JUnit 6 tests |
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

* [v2-memoized-dfs-to-richer-people](../v2-memoized-dfs-to-richer-people/README.md): Memoized DFS to richer people (`O(n + e)` time, `O(n + e)` space)
