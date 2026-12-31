# 1406. Stone Game III — v1: Plain recursion

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Dynamic Programming &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/stone-game-iii/)

## Problem

Stones with values (also negative ones) lie in a row. Alice and Bob take turns, Alice first; each takes 1, 2 or 3 stones from the front. Both play as well as possible. Return `"Alice"`, `"Bob"` or `"Tie"`.

**Example**
```
[1,2,3,7]  → "Bob"
[1,2,3,-9] → "Alice"
[1,2,3,6]  → "Tie"
```

**Constraints**
* `1 <= n <= 5 * 10^4`

## Approach: Plain recursion

> Try all three moves at every position without storing anything.

**Game tree.** The same rule as code; equal positions are computed again and again.

* Time: **O(3^n)** — three moves per position.
* Space: **O(n)** — recursion depth.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1406/v1/StoneGameThree.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1406/v1/StoneGameThreeTest.java` | JUnit 6 tests |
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

* [v2-best-lead-from-the-end](../v2-best-lead-from-the-end/README.md): Best lead from the end (`O(n)` time, `O(1)` space)
