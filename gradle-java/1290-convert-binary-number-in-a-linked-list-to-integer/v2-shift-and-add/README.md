# 1290. Convert Binary Number in a Linked List to Integer — v2: Shift and add

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Linked List &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer/)

## Problem

A linked list of 0s and 1s is a binary number with the highest digit first. Return its decimal value.

**Example**
```
[1,0,1] → 5
[0]     → 0
```

**Constraints**
* at most 30 nodes

## Approach: Shift and add

> Each new digit doubles what was read before.

**Horner's rule.** Start with 0. For every node, shift the value left by one bit and put in the new digit.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1290/v2/BinaryListToInteger.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1290/v2/BinaryListToIntegerTest.java` | JUnit 6 tests |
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

* [v1-build-a-string-and-parse-it](../v1-build-a-string-and-parse-it/README.md): Build a string and parse it (`O(n)` time, `O(n)` space)
