# 432. All O`one Data Structure — v2: Linked list of count buckets

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/all-oone-data-structure/)

## Problem

Keep a count per string with `inc(key)`, `dec(key)` (a key at 0 disappears), `getMaxKey()` and `getMinKey()` (any such key, or `""`), each in O(1) average time.

**Example**
```
inc("hello"), inc("hello"), getMaxKey() → "hello", getMinKey() → "hello"
inc("leet"), getMaxKey() → "hello", getMinKey() → "leet"
```

**Constraints**
* up to `5 * 10^4` calls

## Approach: Linked list of count buckets

> Counts change by one, so a key only ever moves to a neighbouring bucket in a sorted linked list.

**Buckets in order.** A doubly linked list of buckets is sorted by count; each bucket holds the set of keys with that count, and a map finds the bucket of a key. `inc` moves the key to the next bucket,
creating it if its count is not exactly one higher; `dec` does the same to the left. Empty buckets are unlinked, so the ends of the list always hold
the minimum and the maximum.

* Time: **O(1)** — average, per call.
* Space: **O(n)** — keys and buckets.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0432/v2/AllOne.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0432/v2/AllOneTest.java` | JUnit 6 tests |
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

* [v1-hash-map-with-a-scan](../v1-hash-map-with-a-scan/README.md): Hash map with a scan (`O(n)` time, `O(n)` space)
