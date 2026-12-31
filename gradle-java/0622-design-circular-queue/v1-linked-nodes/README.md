# 622. Design Circular Queue — v1: Linked nodes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-circular-queue/)

## Problem

Implement a fixed-capacity circular queue:

* `MyCircularQueue(int k)`
* `boolean enQueue(int value)`, `boolean deQueue()` — return `false` when full / empty.
* `int Front()`, `int Rear()` — return `-1` when empty.
* `boolean isEmpty()`, `boolean isFull()`

**Example**
```
k = 3: enQueue(1) true, enQueue(2) true, enQueue(3) true, enQueue(4) false,
Rear() 3, isFull() true, deQueue() true, enQueue(4) true, Rear() 4
```

**Constraints**
* `1 <= k <= 1000`, up to 3000 calls

## Approach: Linked nodes

> Append at the tail, remove at the head, and count the nodes.

**No fixed array.** Each value gets its own node. The queue is full when the counter reaches `k`. This needs memory only for existing values, but one object for each of them.

* Time: **O(1)** — for every method.
* Space: **O(k)** — one node per value.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0622/v1/MyCircularQueue.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0622/v1/MyCircularQueueTest.java` | JUnit 6 tests |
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

* [v2-array-with-head-and-size](../v2-array-with-head-and-size/README.md): Array with head and size (`O(1)` time, `O(k)` space)
