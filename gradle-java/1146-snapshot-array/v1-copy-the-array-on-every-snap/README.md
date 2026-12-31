# 1146. Snapshot Array — v1: Copy the array on every snap

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/snapshot-array/)

## Problem

Implement an array of the given `length`, all zeros at first, with `set(index, val)`, `snap()` which returns the id of the snapshot just taken
(0, 1, 2, …), and `get(index, snap_id)` which returns the value the index had in that snapshot.

**Example**
```
length = 3: set(0,5), snap() → 0, set(0,6), get(0,0) → 5
```

**Constraints**
* `1 <= length <= 5 * 10^4`, up to `5 * 10^4` calls

## Approach: Copy the array on every snap

> Take a full copy of the array each time; reading a snapshot is then a direct lookup.

**Full copies.** `snap()` clones the whole array into a list. Simple and fast to read, but `k` snapshots of a long array store `k · length` numbers even
if nothing changed.

* Time: **O(length)** — per snap; set and get are O(1).
* Space: **O(length · snaps)** — one copy each.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1146/v1/SnapshotArray.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1146/v1/SnapshotArrayTest.java` | JUnit 6 tests |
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

* [v2-history-per-index-with-binary-search](../v2-history-per-index-with-binary-search/README.md): History per index with binary search (`O(log s)` time, `O(length + sets)` space)
