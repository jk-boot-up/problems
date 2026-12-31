# 2434. Using a Robot to Print the Lexicographically Smallest String — v1: Rescan the rest every time

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/using-a-robot-to-print-the-lexicographically-smallest-string/)

## Problem

A robot holds an empty string `t`. It can take the first character of `s` and append it to `t`, or take the last character of `t` and write it on paper. Continue until both are empty. Return the smallest string (alphabetically) that can be written.

**Example**
```
"zza"  → "azz"
"bac"  → "abc"
"bdda" → "addb"
```

**Constraints**
* `1 <= s.length <= 10^5`

## Approach: Rescan the rest every time

> Same greedy choice, but look through the remaining string to find its smallest letter.

**Plain greedy.** After each push, scan the rest of `s` for its minimum and pop while the top is not larger.

* Time: **O(n²)** — one scan per character.
* Space: **O(n)** — the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2434/v1/RobotWithString.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2434/v1/RobotWithStringTest.java` | JUnit 6 tests |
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

* [v2-stack-and-smallest-letter-ahead](../v2-stack-and-smallest-letter-ahead/README.md): Stack and smallest letter ahead (`O(n + 26)` time, `O(n)` space)
