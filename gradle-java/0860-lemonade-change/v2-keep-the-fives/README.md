# 860. Lemonade Change — v2: Keep the fives

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Greedy &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/lemonade-change/)

## Problem

A lemonade costs $5. Customers pay in order with a $5, $10 or $20 bill, and you start without change. Return whether every customer can get the correct change.

**Example**
```
[5,5,5,10,20]  → true
[5,5,10,10,20] → false
```

**Constraints**
* `1 <= bills.length <= 10^5`

## Approach: Keep the fives

> Give a ten back whenever possible, because fives are useful for every kind of change.

**Count fives and tens.** A ten needs a five back. A twenty needs 15 back: a ten and a five, or three fives. Prefer the ten: it can only be used for a twenty, while fives are needed for everything.

* Time: **O(n)** — one pass.
* Space: **O(1)** — two counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0860/v2/LemonadeChange.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0860/v2/LemonadeChangeTest.java` | JUnit 6 tests |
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

* [v1-try-both-kinds-of-change](../v1-try-both-kinds-of-change/README.md): Try both kinds of change (`O(2^n)` time, `O(n)` space)
