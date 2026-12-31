# 864. Shortest Path to Get All Keys — v1: Orders of the keys

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Shortest Path &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-path-to-get-all-keys/)

## Problem

`@` is the start, `#` a wall, small letters are keys and capital letters their locks. A lock can only be entered with its key. Return the fewest steps to collect all keys, or -1.

**Example**
```
["@.a..","###.#","b.A.B"] → 8
["@..aA","..B#.","....b"] → 6
["@Aa"]                   → -1
```

**Constraints**
* `1 <= m, n <= 30`, 1 to 6 keys

## Approach: Orders of the keys

> Compute the distances for every order in which the keys can be collected.

**Backtracking over orders.** From the current place, a breadth-first search with the present keys gives the distance to every other key. Try each reachable one next and keep the shortest total. With `k` keys there are up to `k!` orders.

* Time: **O(k! · m · n)** — a search for each partial order.
* Space: **O(m · n)** — one search at each of the `k` levels.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0864/v1/ShortestPathAllKeys.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0864/v1/ShortestPathAllKeysTest.java` | JUnit 6 tests |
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

* [v2-bfs-over-position-and-keys](../v2-bfs-over-position-and-keys/README.md): BFS over position and keys (`O(m · n · 2^k)` time, `O(m · n · 2^k)` space)
