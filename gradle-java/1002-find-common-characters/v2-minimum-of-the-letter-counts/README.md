# 1002. Find Common Characters — v2: Minimum of the letter counts

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Counting &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-common-characters/)

## Problem

Return all letters that occur in every word, including repetitions, in any order.

**Example**
```
["bella","label","roller"] → ["e","l","l"]
["cool","lock","cook"]     → ["c","o"]
```

**Constraints**
* up to `100` words with up to `100` lowercase letters

## Approach: Minimum of the letter counts

> A letter is common as often as it occurs in the word where it is rarest.

**26 counters.** Count the letters of each word and keep the smallest count per letter over all words.

* Time: **O(L)** — `L` is the total number of letters, plus 26 per word.
* Space: **O(1)** — two arrays of 26 counters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1002/v2/CommonCharacters.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1002/v2/CommonCharactersTest.java` | JUnit 6 tests |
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

* [v1-cross-out-letters](../v1-cross-out-letters/README.md): Cross out letters (`O(m · L)` time, `O(L)` space)
