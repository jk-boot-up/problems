# 2468. Split Message Based on Limit — v1: Really split every time

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/split-message-based-on-limit/)

## Problem

Split `message` into parts with the suffix `<a/b>` (part `a` of `b`). All parts have exactly the length `limit`, only the last one may be shorter. Use as few parts as possible; return an empty array if it is impossible.

**Example**
```
"short message", limit = 15 → ["short mess<1/2>","age<2/2>"]
```

**Constraints**
* up to `10^4` letters and spaces, `1 <= limit <= 10^4`

## Approach: Really split every time

> Cut the message for 1, 2, 3, … parts until everything fits.

**Simulation.** For each number of parts, add up the space part by part. No formula is needed, but the work is repeated.

* Time: **O(n²)** — up to `n` attempts with up to `n` parts.
* Space: **O(n)** — the parts.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2468/v1/SplitMessage.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2468/v1/SplitMessageTest.java` | JUnit 6 tests |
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

* [v2-find-the-number-of-parts-first](../v2-find-the-number-of-parts-first/README.md): Find the number of parts first (`O(n)` time, `O(n)` space)
