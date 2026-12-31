# 2402. Meeting Rooms III — v2: Two heaps: free and busy rooms

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/meeting-rooms-iii/)

## Problem

There are `n` rooms. Meetings `[start, end)` are served in order of start: each takes the lowest-numbered free room, or, if all are busy, waits for the first room to become free
and keeps its duration. Return the room that hosted the most meetings (lowest number on ties).

**Example**
```
n = 2, [[0,10],[1,5],[2,7],[3,4]]         → 0
n = 3, [[1,20],[2,10],[3,5],[4,9],[6,8]]  → 1
```

**Constraints**
* `1 <= n <= 100`, up to `10^5` meetings, start times are distinct

## Approach: Two heaps: free and busy rooms

> One heap hands out the lowest free room; the other says which busy room frees up first.

**Two heaps.** `free` holds room numbers; `busy` holds `(end time, room)`. At each meeting, move rooms that have ended to `free`. If one is free, use the lowest. Otherwise pop
the earliest `(end, room)` and book it again until `end + duration`. Delayed ends can exceed `int`, so use `long`.

* Time: **O(m log m + m log n)** — sorting, then heap operations.
* Space: **O(n + m)** — heaps and the sorted copy.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2402/v2/MeetingRoomsIII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2402/v2/MeetingRoomsIIITest.java` | JUnit 6 tests |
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

* [v1-scan-the-rooms](../v1-scan-the-rooms/README.md): Scan the rooms (`O(m log m + m · n)` time, `O(n + m)` space)
