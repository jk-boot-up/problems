# 2116. Check if a Parentheses String Can Be Valid — v2: Range of possible balances

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/check-if-a-parentheses-string-can-be-valid/)

## Problem

`locked[i] = '1'` means that `s[i]` is fixed; the other brackets may be changed freely. Return whether `s` can become a valid parentheses string.

**Example**
```
s = "))()))", locked = "010100" → true
s = "()()", locked = "0000"     → true
s = ")", locked = "0"           → false
```

**Constraints**
* `1 <= n <= 10^5`

## Approach: Range of possible balances

> A free position can go up or down, so keep the smallest and largest possible number of open brackets.

**Two bounds.** The length must be even. For a fixed bracket, both bounds change by the same step; for a free one, the lower bound falls and the upper one rises. If the upper bound gets negative, there are too many closing brackets. A negative lower bound is raised by 2 instead of to 0, since all possible balances have the same parity. In the end, 0 must be possible.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2116/v2/ParenthesesCanBeValid.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2116/v2/ParenthesesCanBeValidTest.java` | JUnit 6 tests |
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

* [v1-two-stacks](../v1-two-stacks/README.md): Two stacks (`O(n)` time, `O(n)` space)
