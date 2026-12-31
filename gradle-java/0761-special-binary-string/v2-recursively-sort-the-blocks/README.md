# 761. Special Binary String — v2: Recursively sort the blocks

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Recursion &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/special-binary-string/)

## Problem

A binary string is **special** if it has as many 0s as 1s and every prefix has at least as many 1s as 0s. In one move you may swap two neighbouring non-empty special substrings. Return the largest string
(alphabetically) you can reach.

**Example**
```
"11011000" → "11100100"
"10"       → "10"
```

**Constraints**
* `1 <= s.length <= 50`, `s` is special

## Approach: Recursively sort the blocks

> Read 1 as an opening and 0 as a closing bracket: sort the outer blocks in descending order, after doing the same inside each.

**Balanced brackets.** Cut the string into blocks that cannot be divided further: each starts with 1 and ends with the 0 that balances it. Improve the inside of each block recursively. Neighbouring blocks can be swapped, so they can be put in any order;
descending order gives the largest string.

* Time: **O(n²)** — up to n/2 nesting levels, each copying and comparing O(n) characters.
* Space: **O(n²)** — substrings held along the recursion.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0761/v2/SpecialBinaryString.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0761/v2/SpecialBinaryStringTest.java` | JUnit 6 tests |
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

* [v1-explore-all-swaps](../v1-explore-all-swaps/README.md): Explore all swaps (`O(C(n) · n⁴)` time, `O(C(n) · n)` space)
