# 93. Restore IP Addresses — v1: Three nested loops

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Backtracking &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/restore-ip-addresses/)

## Problem

Return every valid IPv4 address that can be formed by inserting three dots into the digit string `s` (no reordering or removal). A valid part
is 0–255 with no leading zeros.

**Example**
```
"25525511135" → ["255.255.11.135","255.255.111.35"]
"0000"        → ["0.0.0.0"]
"101023"      → ["1.0.10.23","1.0.102.3","10.1.0.23","10.10.2.3","101.0.2.3"]
```

**Constraints**
* `1 <= s.length <= 20`

## Approach: Three nested loops

> Choose the length of each of the first three parts; the fourth takes the rest.

**Brute force.** Each part has one to three digits, so there are only 27 combinations of lengths. Build the four parts for each one and test all of them.

* Time: **O(1)** — 27 combinations with at most 12 digits.
* Space: **O(1)** — four short parts, besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0093/v1/RestoreIPAddresses.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0093/v1/RestoreIPAddressesTest.java` | JUnit 6 tests |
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

* [v2-backtracking-over-four-parts](../v2-backtracking-over-four-parts/README.md): Backtracking over four parts (`O(1)` time, `O(1)` space)
