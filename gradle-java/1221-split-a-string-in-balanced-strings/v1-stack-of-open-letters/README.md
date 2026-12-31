# 1221. Split a String in Balanced Strings — v1: Stack of open letters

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

## Approach: Stack of open letters

> Cancel each letter with an opposite one; an empty stack closes a part.

**Like matching brackets.** If the top of the stack is the other letter, both disappear. Otherwise, push the letter. The stack only ever holds equal letters, so its size is the balance.

* Time: **O(n)** — each letter is pushed or cancels another one.
* Space: **O(n)** — the stack.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1221/v1/BalancedSplit.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1221/v1/BalancedSplitTest.java` | JUnit 6 tests |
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

* [v2-cut-at-every-zero](../v2-cut-at-every-zero/README.md): Cut at every zero (`O(n)` time, `O(1)` space)
