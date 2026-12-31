# 1541. Minimum Insertions to Balance a Parentheses String — v2: Count the missing brackets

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

## Approach: Count the missing brackets

> Keep track of how many closing brackets are still needed.

**Demand of closing brackets.** Each `(` adds 2 to `needed`. If `needed` is odd at this moment, a pair `))` was interrupted: insert one `)` first. Each `)` reduces the demand by 1. If it becomes -1, there was no opening bracket: insert `(`, then one more `)` is needed.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1541/v2/BalanceDoubleParentheses.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1541/v2/BalanceDoubleParenthesesTest.java` | JUnit 6 tests |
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

* [v1-stack-of-open-brackets](../v1-stack-of-open-brackets/README.md): Stack of open brackets (`O(n)` time, `O(n)` space)
