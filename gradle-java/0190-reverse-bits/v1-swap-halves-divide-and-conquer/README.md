# 190. Reverse Bits — v1: Swap halves (divide and conquer)

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Bit Manipulation &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-bits/)

## Problem

Reverse the bits of a 32-bit **unsigned** integer (in Java it arrives in an `int`, so the top bit may be the sign bit).

**Example**
```
Input:  00000010100101000001111010011100   (43261596)
Output: 00111001011110000010100101000000   (964176192)
```

**Constraints**
* The input is a 32-bit binary value.

**Follow-up:** if called many times, how would you optimize it?

## Approach: Swap halves (divide and conquer)

> Swap the two 16-bit halves, then the bytes in each half, then the nibbles, pairs and single bits.

**Masks.** Five mask-and-shift steps swap blocks of 16, 8, 4, 2 and 1 bits. After all five, every bit has moved to its mirror position.

* Time: **O(1)** — five constant steps.
* Space: **O(1)** — one int.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0190/v1/ReverseBits.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0190/v1/ReverseBitsTest.java` | JUnit 6 tests |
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

* [v2-bit-by-bit-shifting](../v2-bit-by-bit-shifting/README.md): Bit-by-bit shifting (`O(1)` time, `O(1)` space)
