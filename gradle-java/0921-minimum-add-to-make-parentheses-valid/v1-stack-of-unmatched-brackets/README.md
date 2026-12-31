# 921. Minimum Add to Make Parentheses Valid — v1: Stack of unmatched brackets

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-add-to-make-parentheses-valid/)

## Problem

Return the fewest parentheses that must be inserted to make `s` valid.

**Example**
```
"())" → 1
"(((" → 3
```

**Constraints**
* `1 <= s.length <= 1000`, only `(` and `)`

## Approach: Stack of unmatched brackets

> Cancel matching pairs on a stack; what is left needs one partner each.

**Stack.** Push every bracket; if a `)` meets a `(` on top, remove the pair instead. The size of the stack at the end is the answer.

* Time: **O(n)** — one pass.
* Space: **O(n)** — the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0921/v1/MinAddParentheses.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0921/v1/MinAddParenthesesTest.java` | JUnit 6 tests |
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

* [v2-balance-counter](../v2-balance-counter/README.md): Balance counter (`O(n)` time, `O(1)` space)
