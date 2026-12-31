# 990. Satisfiability of Equality Equations — v2: Join equals, then check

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

## Approach: Join equals, then check

> All == equations form groups; a != within a group is a contradiction.

**Order matters.** First process all equalities with union-find. Then check the inequalities: both letters must have different roots. Otherwise, give each group its own number.

* Time: **O(n)** — two passes; the chains have at most 26 letters.
* Space: **O(1)** — 26 parents.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0990/v2/EquationsPossible.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0990/v2/EquationsPossibleTest.java` | JUnit 6 tests |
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

* [v1-color-the-groups](../v1-color-the-groups/README.md): Color the groups (`O(n)` time, `O(n)` space)
