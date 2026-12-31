# 67. Add Binary — v1: Large integers

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/add-binary/)

## Problem

Given two binary strings `a` and `b`, return their sum as a binary string.

**Example**
```
a = "11",   b = "1"    → "100"
a = "1010", b = "1011" → "10101"
```

**Constraints**
* `1 <= a.length, b.length <= 10^4`; no leading zeros except "0" itself.

## Approach: Large integers

> Parse both numbers in base 2, add them, and convert back.

**Library arithmetic.** `BigInteger` reads and writes any base. The texts can have 10,000 places, so `Integer.parseInt` would overflow.

* Time: **O(n²)** — `n` is the longer length; the library reads the text in groups and multiplies the whole number so far for each group.
* Space: **O(n)** — the numbers.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0067/v1/AddBinary.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0067/v1/AddBinaryTest.java` | JUnit 6 tests |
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

* [v2-right-to-left-with-carry](../v2-right-to-left-with-carry/README.md): Right-to-left with carry (`O(max(m, n))` time, `O(max(m, n))` space)
