# 443. String Compression — v1: Build a second string

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/string-compression/)

## Problem

Compress `chars` in place: each run of a repeated character becomes the character followed by the run length (if the length is more than
1, written digit by digit). Return the new length.

**Example**
```
["a","a","b","b","c","c","c"] → 6, chars = ["a","2","b","2","c","3"]
["a"]                          → 1
["a","b","b","b","b","b","b","b","b","b","b","b","b"] → 4 ("a","b","1","2")
```

**Constraints**
* `1 <= chars.length <= 2000`

## Approach: Build a second string

> Write letters and counts to a StringBuilder, then copy it back.

**Separate output.** With a separate buffer, nothing unread can be overwritten. The compressed text is never longer than the input, so it always fits.

* Time: **O(n)** — one pass and the copy.
* Space: **O(n)** — the buffer.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0443/v1/StringCompression.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0443/v1/StringCompressionTest.java` | JUnit 6 tests |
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

* [v2-read-write-pointers](../v2-read-write-pointers/README.md): Read/write pointers (`O(n)` time, `O(1)` space)
