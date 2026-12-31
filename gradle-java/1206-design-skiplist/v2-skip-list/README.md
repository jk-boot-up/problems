# 1206. Design Skiplist — v2: Skip list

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

## Approach: Skip list

> Stack sorted linked lists with fewer and fewer nodes, and move down a level whenever the next node is too large.

**Express lanes.** Every node gets a random height: 1, and one more with probability 1/2 each. Level 0 links all nodes, higher levels fewer. A search starts at the top and goes right while the next value is smaller, then down. The last node visited per level is where links must change for
adding and erasing.

* Time: **O(log n)** — on average, per call.
* Space: **O(n)** — two links per node on average.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1206/v2/Skiplist.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1206/v2/SkiplistTest.java` | JUnit 6 tests |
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

* [v1-sorted-linked-list](../v1-sorted-linked-list/README.md): Sorted linked list (`O(n)` time, `O(n)` space)
