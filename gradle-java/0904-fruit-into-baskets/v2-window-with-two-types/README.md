# 904. Fruit Into Baskets — v2: Window with two types

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Sliding Window &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/fruit-into-baskets/)

## Problem

`fruits[i]` is the type of tree `i`. Starting at any tree, you move right and must pick one fruit from every tree, but you have only two baskets, each for a single type. Return the most
fruits you can pick.

**Example**
```
[1,2,1]      → 3
[0,1,2,2]    → 3
[1,2,3,2,2]  → 4
```

**Constraints**
* `1 <= fruits.length <= 10^5`

## Approach: Window with two types

> Two baskets mean two types: find the longest stretch of trees with at most two different fruits.

**Longest window with at most two types.** Count the types in the window. When a third appears, drop trees from the left until one type is gone. The longest window seen is the answer.

* Time: **O(n)** — both ends only move right.
* Space: **O(1)** — at most three types are in the map at once.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0904/v2/FruitIntoBaskets.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0904/v2/FruitIntoBasketsTest.java` | JUnit 6 tests |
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

* [v1-start-at-every-tree](../v1-start-at-every-tree/README.md): Start at every tree (`O(n²)` time, `O(1)` space)
