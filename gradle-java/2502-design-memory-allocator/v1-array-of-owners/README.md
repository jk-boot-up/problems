# 2502. Design Memory Allocator — v1: Array of owners

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-memory-allocator/)

## Problem

A memory array has `n` free units. `allocate(size, mID)` takes the leftmost run of `size` free units for `mID` and returns its start, or `-1`.
`freeMemory(mID)` frees all units owned by `mID` and returns how many there were.

**Example**
```
n = 10: allocate(1,1) → 0, allocate(1,2) → 1, allocate(1,3) → 2
freeMemory(2) → 1, allocate(3,4) → 3, allocate(1,1) → 1
allocate(1,1) → 6, freeMemory(1) → 3, allocate(10,2) → -1, freeMemory(7) → 0
```

**Constraints**
* `1 <= n, size, mID <= 1000`, up to `1000` calls

## Approach: Array of owners

> Store the owner of each unit; scan for a long enough run of zeros to allocate, and clear matching units to free.

**Simulate the memory.** `owner[i]` is the mID holding unit `i`, or 0. Allocation counts consecutive zeros and stops at the first run of length `size`.
Freeing scans the whole array.

* Time: **O(n)** — per call.
* Space: **O(n)** — the array.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2502/v1/MemoryAllocator.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2502/v1/MemoryAllocatorTest.java` | JUnit 6 tests |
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

* [v2-sorted-map-of-free-blocks](../v2-sorted-map-of-free-blocks/README.md): Sorted map of free blocks (`O(b + log b)` time, `O(b)` space)
