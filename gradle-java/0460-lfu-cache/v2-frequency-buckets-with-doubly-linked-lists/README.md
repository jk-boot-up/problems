# 460. LFU Cache — v2: Frequency buckets with doubly linked lists

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lfu-cache/)

## Problem

Design a cache with a fixed `capacity` that evicts the **least frequently used** key when full; ties go to the least recently used key.
`get` and `put` both count as a use, and each must run in O(1) average time.

**Example**
```
capacity = 2
put(1,1), put(2,2), get(1) → 1
put(3,3) evicts 2,  get(2) → -1, get(3) → 3
put(4,4) evicts 1,  get(1) → -1, get(3) → 3, get(4) → 4
```

**Constraints**
* `1 <= capacity <= 10^4`, up to `2 * 10^5` calls

## Approach: Frequency buckets with doubly linked lists

> Group keys by use count; each count has its own recency list, and minFreq points at the list to evict from.

**One recency list per count.** A hash map finds the node of a key. A second map goes from a use count to a doubly linked list of the nodes
with that count, newest first. Using a key moves its node from list `f` to list `f + 1`. If list `f` was the minimum and is now empty, the
minimum becomes `f + 1`. A new key always resets the minimum to 1. Eviction removes the tail of the `minFreq` list.

* Time: **O(1)** — every operation is a few map lookups and pointer changes.
* Space: **O(capacity)** — one node per key.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0460/v2/LFUCache.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0460/v2/LFUCacheTest.java` | JUnit 6 tests |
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

* [v1-scan-for-the-victim](../v1-scan-for-the-victim/README.md): Scan for the victim (`O(n)` time, `O(n)` space)
