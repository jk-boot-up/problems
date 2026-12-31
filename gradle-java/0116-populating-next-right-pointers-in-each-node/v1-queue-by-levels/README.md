# 116. Populating Next Right Pointers in Each Node — v1: Queue by levels

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Tree BFS &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/populating-next-right-pointers-in-each-node/)

## Problem

In a **perfect** binary tree (all leaves on the same level, every parent has two children), set each `next` pointer to the node on its right,
or `null` at the end of a level. Use O(1) extra space.

**Example**
```
[1,2,3,4,5,6,7] → levels linked: 1 → null; 2 → 3 → null; 4 → 5 → 6 → 7 → null
```

**Constraints**
* `0 <= n <= 2^12 - 1`

## Approach: Queue by levels

> Link each node to its successor in the queue as long as the level continues.

**Breadth-first search.** The size of the queue at the beginning of a level tells how many nodes belong to it. The last node of the level keeps `null`. This works for every tree, not only for perfect ones.

* Time: **O(n)** — each node enters the queue once.
* Space: **O(n)** — the last level holds half of the nodes.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0116/v1/PopulatingNextRightPerfect.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0116/v1/PopulatingNextRightPerfectTest.java` | JUnit 6 tests |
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

* [v2-use-the-level-above](../v2-use-the-level-above/README.md): Use the level above (`O(n)` time, `O(1)` space)
