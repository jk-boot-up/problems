# 1488. Avoid Flood in The City — v2: Sorted set of dry days

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/avoid-flood-in-the-city/)

## Problem

`rains[i] > 0`: it rains on this lake, which becomes full; a full lake must not get rain again. `rains[i] == 0`: choose one lake to dry. Return an array with -1 for rainy days and the chosen lake for dry days, or an empty array if a flood cannot be avoided. Any valid answer is fine.

**Example**
```
[1,2,3,4]     → [-1,-1,-1,-1]
[1,2,0,0,2,1] → [-1,-1,2,1,-1,-1]
[1,2,0,1,2]   → []
```

**Constraints**
* `1 <= rains.length <= 10^5`

## Approach: Sorted set of dry days

> When it rains on a full lake, use the first dry day after its last rain.

**Decide late.** Keep the unused dry days in a sorted set. When a full lake gets rain again, it must have been dried after its last rain: take the earliest such day. Later days stay available, since they can serve more lakes. If there is none, a flood is certain. Unused dry days get any lake, for example 1.

* Time: **O(n log n)** — operations on the sorted set.
* Space: **O(n)** — full lakes and dry days.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1488/v2/AvoidFlood.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1488/v2/AvoidFloodTest.java` | JUnit 6 tests |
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

* [v1-scan-for-a-dry-day](../v1-scan-for-a-dry-day/README.md): Scan for a dry day (`O(n²)` time, `O(n)` space)
