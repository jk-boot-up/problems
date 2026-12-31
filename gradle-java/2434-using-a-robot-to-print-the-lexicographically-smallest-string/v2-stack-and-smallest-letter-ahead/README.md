# 2434. Using a Robot to Print the Lexicographically Smallest String — v2: Stack and smallest letter ahead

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

## Approach: Stack and smallest letter ahead

> Print the top of the robot's string as soon as nothing smaller is still to come.

**Look ahead.** `t` is a stack. Push the next character. Then, while the top is not larger than the smallest character still in `s`, writing it now is the best choice. Counts of the remaining letters give that
smallest character; it only moves up the alphabet.

* Time: **O(n + 26)** — each character is pushed and popped once.
* Space: **O(n)** — the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2434/v2/RobotWithString.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2434/v2/RobotWithStringTest.java` | JUnit 6 tests |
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

* [v1-rescan-the-rest-every-time](../v1-rescan-the-rest-every-time/README.md): Rescan the rest every time (`O(n²)` time, `O(n)` space)
