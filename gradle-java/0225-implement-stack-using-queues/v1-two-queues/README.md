# 225. Implement Stack using Queues — v1: Two queues

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/implement-stack-using-queues/)

## Problem

Implement a LIFO stack (`push`, `pop`, `top`, `empty`) using only queue operations (add to back, remove/peek from front, size, isEmpty).

**Example**
```
push(1); push(2); top() → 2; pop() → 2; empty() → false
```

**Constraints**
* At most 100 calls; `pop`/`top` are only called on a non-empty stack.

## Approach: Two queues

> Move all but the last element to a second queue when removing.

**Expensive removal.** `push` simply appends and remembers the top. For `pop`, the last element must become the first: move all others to the helper queue, the last one moved becomes the new top, and both queues change roles.

* Time: **O(n)** — for `pop`; the other methods take O(1).
* Space: **O(n)** — both queues.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0225/v1/MyStack.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0225/v1/MyStackTest.java` | JUnit 6 tests |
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

* [v2-one-queue-with-rotation](../v2-one-queue-with-rotation/README.md): One queue with rotation (`O(n)` time, `O(n)` space)
