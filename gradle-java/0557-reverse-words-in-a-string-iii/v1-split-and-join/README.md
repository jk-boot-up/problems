# 557. Reverse Words in a String III — v1: Split and join

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-words-in-a-string-iii/)

## Problem

Reverse the characters of every word in `s` while keeping the word order and the single spaces.

**Example**
```
"Let's take LeetCode contest" → "s'teL ekat edoCteeL tsetnoc"
```

**Constraints**
* `1 <= s.length <= 5 * 10^4`; words are separated by single spaces.

## Approach: Split and join

> Reverse each word as a text of its own and join all of them again.

**Library functions.** `split` separates the words, `reverse` turns each one around. Many short texts are created on the way.

* Time: **O(n)** — each letter is copied a constant number of times.
* Space: **O(n)** — the words.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0557/v1/ReverseWordsIII.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0557/v1/ReverseWordsIIITest.java` | JUnit 6 tests |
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

* [v2-reverse-each-word](../v2-reverse-each-word/README.md): Reverse each word (`O(n)` time, `O(n)` space)
