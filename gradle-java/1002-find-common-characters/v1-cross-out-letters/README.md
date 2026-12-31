# 1002. Find Common Characters — v1: Cross out letters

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

## Approach: Cross out letters

> Take each letter of the first word and cross it out in all others.

**Like on paper.** A letter of the first word is common if it can still be found in every other word; the found copies are removed, so that repetitions are counted correctly.

* Time: **O(m · L)** — for each of the `m` letters of the first word, a search in all words.
* Space: **O(L)** — the changeable copies.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1002/v1/CommonCharacters.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1002/v1/CommonCharactersTest.java` | JUnit 6 tests |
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

* [v2-minimum-of-the-letter-counts](../v2-minimum-of-the-letter-counts/README.md): Minimum of the letter counts (`O(L)` time, `O(1)` space)
