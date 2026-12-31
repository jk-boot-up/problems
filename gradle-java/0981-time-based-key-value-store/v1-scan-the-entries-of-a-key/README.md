# 981. Time Based Key-Value Store — v1: Scan the entries of a key

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Binary Search &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/time-based-key-value-store/)

## Problem

Implement `TimeMap`:
* `set(key, value, timestamp)` stores a value; timestamps for set calls are strictly increasing;
* `get(key, timestamp)` returns the value set for `key` at the largest `timestamp_prev <= timestamp`, or `""` if none.

**Example**
```
set("foo","bar",1); get("foo",1) → "bar"; get("foo",3) → "bar";
set("foo","bar2",4); get("foo",4) → "bar2"; get("foo",5) → "bar2"
```

**Constraints**
* `1 <= timestamp <= 10^7`; at most `2 * 10^5` calls.

## Approach: Scan the entries of a key

> Store all entries of a key in a list and go through it from the end.

**Linear search.** Timestamps arrive in ascending order, so the first entry from the end that is not too new is the answer. For keys with many entries, this can take long.

* Time: **O(n)** — for `get`; `set` takes O(1).
* Space: **O(n)** — all entries.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0981/v1/TimeMap.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0981/v1/TimeMapTest.java` | JUnit 6 tests |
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

* [v2-hash-map-of-sorted-lists](../v2-hash-map-of-sorted-lists/README.md): Hash map of sorted lists (`O(log n)` time, `O(n)` space)
