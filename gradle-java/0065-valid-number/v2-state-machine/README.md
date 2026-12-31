# 65. Valid Number — v2: State machine

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-number/)

## Problem

Return `true` if `s` is a valid number: an integer or decimal (optional sign, digits with at most one dot and at least one digit), optionally
followed by `e`/`E` and an integer exponent (optional sign, at least one digit).

**Example**
```
valid:   "2", "0089", "-0.1", "+3.14", "4.", "-.9", "2e10", "-90E3", "3e+7", "53.5e93"
invalid: "abc", "1a", "1e", "e3", "99e2.5", "--6", "-+3", "95a54e53", "."
```

**Constraints**
* `1 <= s.length <= 20`

## Approach: State machine

> A table says which state follows for each kind of character.

**Automaton.** The states describe what has been read: nothing, a sign, digits, a point with or without digits before, digits behind the point, `e`, a sign behind `e`, digits behind `e`. A missing transition means an invalid text. At the end, the state must be one where a number may stop.

* Time: **O(n)** — one lookup per character.
* Space: **O(1)** — a table with 8 rows.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0065/v2/ValidNumber.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0065/v2/ValidNumberTest.java` | JUnit 6 tests |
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

* [v1-single-scan-with-flags](../v1-single-scan-with-flags/README.md): Single scan with flags (`O(n)` time, `O(1)` space)
