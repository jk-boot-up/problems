# 535. Encode and Decode TinyURL — v1: Random codes

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/encode-and-decode-tinyurl/)

## Problem

Design `encode(longUrl)`, which returns a short URL, and `decode(shortUrl)`, which returns the original one. How the short code is made is up to you.

**Example**
```
encode("https://leetcode.com/problems/design-tinyurl") → "http://tinyurl.com/…"
decode(that)                                          → the original URL
```

**Constraints**
* `1 <= url.length <= 10^4`

## Approach: Random codes

> Draw six random symbols and store them in a map; draw again if the code is taken.

**Codes that cannot be guessed.** With a counter, neighbouring codes are easy to guess. Random codes avoid that. A map from code to link decodes; repeated codes are extremely rare and simply drawn again.

* Time: **O(L)** — expected, per call.
* Space: **O(n · L)** — the map.

Hash lookups use `MyHashMap` / `MyHashSet`, our own hash table (bucket array, chaining, resizing), instead of `java.util.HashMap`.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0535/v1/TinyUrlCodec.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0535/v1/TinyUrlCodecTest.java` | JUnit 6 tests |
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

* [v2-counter-in-base-62](../v2-counter-in-base-62/README.md): Counter in base 62 (`O(L)` time, `O(n · L)` space)
