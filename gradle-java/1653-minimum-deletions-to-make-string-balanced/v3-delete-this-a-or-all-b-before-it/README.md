# 1653. Minimum Deletions to Make String Balanced — v3: Delete this a, or all b before it

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** String &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-deletions-to-make-string-balanced/)

## Problem

A string of `a` and `b` is balanced if no `b` stands before an `a`. Return the fewest deletions that make `s` balanced.

**Example**
```
"aababbab" → 2
"bbaaaaabb" → 2
```

**Constraints**
* `1 <= s.length <= 10^5`

## Approach: Delete this a, or all b before it

> Each a after some b is a conflict: remove that a, or all the b seen so far.

**Two numbers.** `deletions` is the best result for the part read so far, `b` the number of `b` in it. A `b` never causes harm at the end. For an `a`, either delete it (`deletions + 1`), or keep it and delete every `b` before it (`b`).

* Time: **O(n)** — one pass.
* Space: **O(1)**

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1653/v3/MinDeletionsBalanced.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1653/v3/MinDeletionsBalancedTest.java` | JUnit 6 tests |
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

* [v1-try-every-border](../v1-try-every-border/README.md): Try every border (`O(n²)` time, `O(1)` space)
* [v2-prefix-and-suffix-counts](../v2-prefix-and-suffix-counts/README.md): Prefix and suffix counts (`O(n)` time, `O(n)` space)
