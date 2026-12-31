# 460. LFU Cache — v1: Scan for the victim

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

## Approach: Scan for the victim

> Store a count and a timestamp per key; when full, scan every key for the smallest (count, time).

**Counters and a clock.** Each key stores its value, its use count and the time of its last use. Both operations are a map lookup, except
when the cache is full: then look at every key and drop the one with the smallest count, breaking ties by the oldest time.

* Time: **O(n)** — an evicting put scans all keys; get is O(1).
* Space: **O(n)** — one entry per key.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0460/v1/LFUCache.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0460/v1/LFUCacheTest.java` | JUnit 6 tests |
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

* [v2-frequency-buckets-with-doubly-linked-lists](../v2-frequency-buckets-with-doubly-linked-lists/README.md): Frequency buckets with doubly linked lists (`O(1)` time, `O(capacity)` space)
