# 1108. Defanging an IP Address — v1: Library replace

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Strings &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/defanging-an-ip-address/)

## Problem

Return the IP address with every `.` replaced by `[.]`.

**Example**
```
"1.1.1.1" → "1[.]1[.]1[.]1"
```

**Constraints**
* a valid IPv4 address

## Approach: Library replace

> Let String.replace do the work.

**One call.** `replace` works with plain text; `replaceAll` would treat the dot as a regular expression.

* Time: **O(n)** — one pass inside the library.
* Space: **O(n)** — the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1108/v1/DefangIpAddress.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1108/v1/DefangIpAddressTest.java` | JUnit 6 tests |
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

* [v2-copy-with-replacement](../v2-copy-with-replacement/README.md): Copy with replacement (`O(n)` time, `O(n)` space)
