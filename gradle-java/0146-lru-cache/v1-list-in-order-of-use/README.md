# 146. LRU Cache — v1: List in order of use

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lru-cache/)

## Problem

Design a **Least Recently Used** cache with a fixed `capacity`:
* `int get(int key)`: return the value if the key exists, otherwise `-1`. A successful get marks the key as most recently used.
* `void put(int key, int value)`: insert or update the key. If this exceeds the capacity, evict the **least recently used** key.

Both operations must run in **O(1)** average time.

**Example**
```
LRUCache(2); put(1,1); put(2,2); get(1) → 1; put(3,3) evicts 2; get(2) → -1;
put(4,4) evicts 1; get(1) → -1; get(3) → 3; get(4) → 4
```

**Constraints**
* `1 <= capacity <= 3000`; at most `2 * 10^5` calls.

## Approach: List in order of use

> Keep all pairs in one list; the oldest one is at the front.

**One simple structure.** Each entry is a pair of key and value. `get` and `put` search the list for the key and move the pair to the end, so the end is the most recently used one. If the list becomes too long, remove the first pair.

* Time: **O(capacity)** — per call, for the search and the removal inside the list.
* Space: **O(capacity)** — one pair per cached key.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0146/v1/LRUCache.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0146/v1/LRUCacheTest.java` | JUnit 6 tests |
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

* [v2-hash-map-doubly-linked-list](../v2-hash-map-doubly-linked-list/README.md): Hash map + doubly linked list (`O(1)` time, `O(capacity)` space)
