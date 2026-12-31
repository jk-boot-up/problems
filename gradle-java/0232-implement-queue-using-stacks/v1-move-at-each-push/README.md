# 232. Implement Queue using Stacks — v1: Move at each push

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/implement-queue-using-stacks/)

## Problem

Implement a FIFO queue (`push`, `pop`, `peek`, `empty`) using only two stacks (push to top, pop/peek from top, size, isEmpty).

**Example**
```
push(1); push(2); peek() → 1; pop() → 1; empty() → false
```

**Constraints**
* At most 100 calls; `pop`/`peek` are only called on a non-empty queue.

**Follow-up:** amortized O(1) per operation.

## Approach: Move at each push

> Keep the front on top by moving everything twice for a new element.

**Expensive insertion.** To put the new element at the bottom, move all others to a second stack, push the new one, and move them back. Reading and removing are simple, but `push` always handles the whole queue.

* Time: **O(n)** — for `push`; the other methods take O(1).
* Space: **O(n)** — both stacks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0232/v1/MyQueue.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0232/v1/MyQueueTest.java` | JUnit 6 tests |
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

* [v2-two-stacks-lazy-transfer](../v2-two-stacks-lazy-transfer/README.md): Two stacks, lazy transfer (`O(1)` time, `O(n)` space)
