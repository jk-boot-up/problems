# 1221. Split a String in Balanced Strings — v2: Cut at every zero

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/split-a-string-in-balanced-strings/)

## Problem

The balanced string `s` has equally many `L` and `R`. Split it into as many balanced parts as possible and return their number.

**Example**
```
"RLRRLLRLRL" → 4   (RL, RRLL, RL, RL)
"RLRRRLLRLL" → 2   (RL, RRRLLRLL)
"LLLLRRRR"   → 1
```

**Constraints**
* `2 <= s.length <= 1000`

## Approach: Cut at every zero

> Whenever as many L as R were read, a part can be closed.

**Cut as early as possible.** Count `L` as +1 and `R` as -1. Each time the balance is 0, a balanced part ends. Cutting there is never bad: the rest is balanced too.

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1221/v2/BalancedSplit.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1221/v2/BalancedSplitTest.java` | JUnit 6 tests |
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

* [v1-stack-of-open-letters](../v1-stack-of-open-letters/README.md): Stack of open letters (`O(n)` time, `O(n)` space)
