# 1606. Find Servers That Handled Most Number of Requests — v2: Sorted set and heap

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Heap &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-servers-that-handled-most-number-of-requests/)

## Problem

Request `i` arrives at `arrival[i]` and takes `load[i]`. It goes to server `i % k` if this one is free, otherwise to the next free one in circular order; if all are busy, it is dropped. Return all servers that handled the most requests, in any order.

**Example**
```
k = 3, arrival = [1,2,3,4,5], load = [5,2,3,3,3] → [1]
k = 3, arrival = [1,2,3], load = [10,12,11]      → [0,1,2]
```

**Constraints**
* up to `10^5` servers and requests, arrival strictly increasing

## Approach: Sorted set and heap

> A heap releases finished servers; a sorted set finds the next free one in the circle.

**Two structures.** Busy servers lie in a heap by their end time. Before each request, all servers that have finished return to the sorted set of free ones. There, `ceiling(i % k)` is the next free server; if there is none, the circle continues with the smallest.

* Time: **O((n + k) log k)** — every request moves one server between the two structures.
* Space: **O(k)** — each server is in one of them.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1606/v2/BusiestServers.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1606/v2/BusiestServersTest.java` | JUnit 6 tests |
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

* [v1-ask-one-server-after-another](../v1-ask-one-server-after-another/README.md): Ask one server after another (`O(n · k)` time, `O(k)` space)
