# 468. Validate IP Address — v1: Regular expressions

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/validate-ip-address/)

## Problem

Return `"IPv4"`, `"IPv6"` or `"Neither"`. IPv4 has four decimal parts from 0 to 255 without leading zeros, separated by dots. IPv6 has eight parts of 1 to 4 hexadecimal digits, separated by colons
(leading zeros allowed).

**Example**
```
"172.16.254.1"                     → "IPv4"
"2001:0db8:85a3:0:0:8A2E:0370:7334" → "IPv6"
"256.256.256.256"                  → "Neither"
```

**Constraints**
* only English letters, digits, `.` and `:`

## Approach: Regular expressions

> Describe each format with one pattern and match the whole string.

**Patterns.** An IPv4 part is `25[0-5]`, `2[0-4]d`, `1dd`, or one or two digits without a leading zero. An IPv6 part is 1 to 4 hex digits. Repeat each with its separator.

* Time: **O(n)** — the patterns need no real backtracking.
* Space: **O(1)** — compiled once.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0468/v1/ValidateIPAddress.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0468/v1/ValidateIPAddressTest.java` | JUnit 6 tests |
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

* [v2-split-and-check-each-part](../v2-split-and-check-each-part/README.md): Split and check each part (`O(n)` time, `O(n)` space)
