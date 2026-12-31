# 990. Satisfiability of Equality Equations — v1: Color the groups

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Union Find &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/satisfiability-of-equality-equations/)

## Problem

Each equation is `"x==y"` or `"x!=y"` with single letters. Return whether numbers can be assigned to the letters so that all equations hold.

**Example**
```
["a==b","b!=a"] → false
["b==a","a==b"] → true
```

**Constraints**
* `1 <= equations.length <= 500`

## Approach: Color the groups

> Letters are nodes, equalities are edges; a depth-first search colors each connected group.

**Connected components.** Build the graph from the `==` equations and give each component a number. In every `!=` equation, the numbers must differ.

* Time: **O(n)** — every edge is visited twice.
* Space: **O(n)** — the adjacency lists.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0990/v1/EquationsPossible.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0990/v1/EquationsPossibleTest.java` | JUnit 6 tests |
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

* [v2-join-equals-then-check](../v2-join-equals-then-check/README.md): Join equals, then check (`O(n)` time, `O(1)` space)
