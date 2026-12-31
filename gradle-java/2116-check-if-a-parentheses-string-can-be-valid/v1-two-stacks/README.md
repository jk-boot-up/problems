# 2116. Check if a Parentheses String Can Be Valid — v1: Two stacks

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

## Approach: Two stacks

> Keep the positions of fixed opening and of free brackets and match them.

**Matching.** A fixed `)` is matched with a fixed `(` first, otherwise with a free position before it. At the end, each remaining fixed `(` needs a free position behind it. Free positions that are left pair up among themselves, because the length is even.

* Time: **O(n)** — each position is pushed and popped once.
* Space: **O(n)** — the stacks.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2116/v1/ParenthesesCanBeValid.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2116/v1/ParenthesesCanBeValidTest.java` | JUnit 6 tests |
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

* [v2-range-of-possible-balances](../v2-range-of-possible-balances/README.md): Range of possible balances (`O(n)` time, `O(1)` space)
