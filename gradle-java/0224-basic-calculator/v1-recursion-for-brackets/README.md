# 224. Basic Calculator — v1: Recursion for brackets

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/basic-calculator/)

## Problem

Evaluate a valid expression string `s` containing non-negative integers, `+`, `-`, parentheses and spaces. `-` may also be unary
(e.g. `"-(2 + 3)"`). Do not use `eval`.

**Example 1**
```
Input:  s = "1 + 1"
Output: 2
```

**Example 2**
```
Input:  s = " 2-1 + 2 "
Output: 3
```

**Example 3**
```
Input:  s = "(1+(4+5+2)-3)+(6+8)"
Output: 23
```

**Constraints**
* `1 <= s.length <= 3 * 10^5`; the result and intermediate values fit in 32-bit integers.

## Approach: Recursion for brackets

> Each bracket is an own small calculation with a call of its own.

**One method per level.** `sum` adds signed terms until a closing bracket or the end. A term is a number or a bracket, for which `sum` calls itself. The position is shared by all calls.

* Time: **O(n)** — each character is read once.
* Space: **O(n)** — recursion depth for nested brackets.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0224/v1/BasicCalculator.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0224/v1/BasicCalculatorTest.java` | JUnit 6 tests |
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

* [v2-sign-stack](../v2-sign-stack/README.md): Sign stack (`O(n)` time, `O(n)` space)
