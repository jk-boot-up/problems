# 1190. Reverse Substrings Between Each Pair of Parentheses — v1: Reverse with a stack of positions

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-substrings-between-each-pair-of-parentheses/)

## Problem

Reverse the text in each pair of matching brackets, from the innermost outwards, and return the result without brackets.

**Example**
```
"(abcd)"        → "dcba"
"(u(love)i)"    → "iloveu"
"(ed(et(oc))el)" → "leetcode"
```

**Constraints**
* `1 <= s.length <= 2000`, brackets are balanced

## Approach: Reverse with a stack of positions

> At each closing bracket, reverse the part of the output that began at the matching opening one.

**Simulate.** Remember the output length at every `(`. At `)`, reverse everything written since then.

* Time: **O(n²)** — deeply nested text is reversed again and again.
* Space: **O(n)** — output and stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1190/v1/ReverseParentheses.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1190/v1/ReverseParenthesesTest.java` | JUnit 6 tests |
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

* [v2-walk-through-the-brackets](../v2-walk-through-the-brackets/README.md): Walk through the brackets (`O(n)` time, `O(n)` space)
