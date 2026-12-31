# 1206. Design Skiplist — v1: Sorted linked list

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-skiplist/)

## Problem

Design a skip list without built-in libraries: `search(target)`, `add(num)` (duplicates allowed) and `erase(num)` (removes one copy, false if there is none), each in O(log n) on average.

**Example**
```
add(1), add(2), add(3), search(0) → false
add(4), search(1) → true
erase(0) → false, erase(1) → true, search(1) → false
```

**Constraints**
* up to `5 * 10^4` calls, values up to `2 * 10^4`

## Approach: Sorted linked list

> One sorted list, always searched from the start.

**Only the bottom level.** Without the upper levels, every call walks past all smaller values.

* Time: **O(n)** — per call.
* Space: **O(n)** — one link per node.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1206/v1/Skiplist.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1206/v1/SkiplistTest.java` | JUnit 6 tests |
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

* [v2-skip-list](../v2-skip-list/README.md): Skip list (`O(log n)` time, `O(n)` space)
