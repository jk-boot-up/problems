# 1541. Minimum Insertions to Balance a Parentheses String — v1: Stack of open brackets

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-insertions-to-balance-a-parentheses-string/)

## Problem

Each `(` must be closed by two consecutive `))`. Return the smallest number of brackets that must be inserted to make `s` balanced.

**Example**
```
"(()))"  → 1
"())"    → 0
"))())(" → 3
```

**Constraints**
* `1 <= s.length <= 10^5`

## Approach: Stack of open brackets

> Look at closing brackets in pairs and match them with a stack.

**Matching.** For a `)`, check whether the next character is one too. If not, one must be inserted. Then the pair needs an open bracket from the stack; if it is empty, insert one. At the end, each remaining `(` needs two closing brackets.

* Time: **O(n)** — each character once.
* Space: **O(n)** — the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1541/v1/BalanceDoubleParentheses.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1541/v1/BalanceDoubleParenthesesTest.java` | JUnit 6 tests |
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

* [v2-count-the-missing-brackets](../v2-count-the-missing-brackets/README.md): Count the missing brackets (`O(n)` time, `O(1)` space)
