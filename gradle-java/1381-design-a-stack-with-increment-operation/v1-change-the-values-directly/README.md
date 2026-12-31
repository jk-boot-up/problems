# 1381. Design a Stack With Increment Operation — v1: Change the values directly

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-a-stack-with-increment-operation/)

## Problem

Implement `CustomStack`:

* `CustomStack(int maxSize)` — pushes beyond `maxSize` elements are ignored.
* `void push(int x)`, `int pop()` (returns `-1` when empty).
* `void increment(int k, int val)` — add `val` to the bottom `k` elements (all of them if fewer).

**Example**
```
CustomStack(3); push(1); push(2); pop() → 2; push(2); push(3); push(4) (ignored);
increment(5,100); increment(2,100); pop() → 103; pop() → 202; pop() → 201; pop() → -1
```

**Constraints**
* `1 <= maxSize, x, k <= 1000`; up to 1000 calls of each method

## Approach: Change the values directly

> Add the amount to each of the lowest k elements.

**Direct translation.** The stack is an array with a counter. `push` and `pop` are fast, but `increment` touches up to `k` values.

* Time: **O(k)** — for `increment`; O(1) for `push` and `pop`.
* Space: **O(maxSize)** — the array.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1381/v1/CustomStack.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1381/v1/CustomStackTest.java` | JUnit 6 tests |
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

* [v2-lazy-increments](../v2-lazy-increments/README.md): Lazy increments (`O(1)` time, `O(maxSize)` space)
