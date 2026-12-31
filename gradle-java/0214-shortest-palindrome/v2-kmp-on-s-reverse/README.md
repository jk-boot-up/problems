# 214. Shortest Palindrome — v2: KMP on s + reverse

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** String Matching &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/shortest-palindrome/)

## Problem

Add characters in front of `s` to make it a palindrome. Return the shortest possible result.

**Example**
```
"aacecaaa" → "aaacecaaa"
"abcd"     → "dcbabcd"
```

**Constraints**
* `0 <= s.length <= 5 * 10^4`

## Approach: KMP on s + reverse

> Find the longest palindrome at the start of s; only the rest has to be mirrored in front.

**Prefix that equals a reversed suffix.** A prefix of `s` is a palindrome exactly if it is also the end of `reverse(s)`. The KMP failure table of `s + "#" + reverse(s)` gives at its last position the longest prefix of `s` with this property. Put the reversed remainder in front.

* Time: **O(n)** — one failure table of length 2n + 1.
* Space: **O(n)** — the table.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0214/v2/ShortestPalindrome.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0214/v2/ShortestPalindromeTest.java` | JUnit 6 tests |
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

* [v1-test-every-prefix](../v1-test-every-prefix/README.md): Test every prefix (`O(n²)` time, `O(n)` space)
