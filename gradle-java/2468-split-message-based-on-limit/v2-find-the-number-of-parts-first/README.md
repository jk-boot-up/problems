# 2468. Split Message Based on Limit — v2: Find the number of parts first

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Enumeration &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/split-message-based-on-limit/)

## Problem

Split `message` into parts with the suffix `<a/b>` (part `a` of `b`). All parts have exactly the length `limit`, only the last one may be shorter. Use as few parts as possible; return an empty array if it is impossible.

**Example**
```
"short message", limit = 15 → ["short mess<1/2>","age<2/2>"]
```

**Constraints**
* up to `10^4` letters and spaces, `1 <= limit <= 10^4`

## Approach: Find the number of parts first

> For a given number of parts, the space for the message is easy to compute; take the smallest number that is enough.

**Count digits.** With `b` parts, all suffixes together take `3b` characters for `<`, `/`, `>`, then `b · len(b)` for the totals, and the digits of all numbers 1 to `b`. The last sum grows with `b`. The parts are enough if `b · limit` minus these characters is at least the message length. If not even one character fits beside `<b/b>`, stop. Then cut the message.

* Time: **O(n)** — at most `n` tests, then one pass.
* Space: **O(n)** — the parts.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2468/v2/SplitMessage.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2468/v2/SplitMessageTest.java` | JUnit 6 tests |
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

* [v1-really-split-every-time](../v1-really-split-every-time/README.md): Really split every time (`O(n²)` time, `O(n)` space)
