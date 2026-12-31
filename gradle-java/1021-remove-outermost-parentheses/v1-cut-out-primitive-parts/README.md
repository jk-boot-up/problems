# 1021. Remove Outermost Parentheses — v1: Cut out primitive parts

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/remove-outermost-parentheses/)

## Problem

A valid parentheses string is a chain of primitive parts, which cannot be split any further. Remove the outer pair of each primitive part.

**Example**
```
"(()())(())" → "()()()"
"()()"       → ""
```

**Constraints**
* `1 <= s.length <= 10^5`, `s` is valid

## Approach: Cut out primitive parts

> Find the end of each part and copy everything between its first and last bracket.

**Balance zero.** A primitive part ends where the balance returns to 0. Take the substring without its first and last character and continue behind it.

* Time: **O(n)** — finding and copying each part.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1021/v1/RemoveOuterParentheses.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1021/v1/RemoveOuterParenthesesTest.java` | JUnit 6 tests |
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

* [v2-depth-counter](../v2-depth-counter/README.md): Depth counter (`O(n)` time, `O(n)` space)
