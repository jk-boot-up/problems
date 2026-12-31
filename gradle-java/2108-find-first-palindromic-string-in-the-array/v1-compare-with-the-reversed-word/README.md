# 2108. Find First Palindromic String in the Array — v1: Compare with the reversed word

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/find-first-palindromic-string-in-the-array/)

## Problem

Return the first string in `words` that is a palindrome, or `""` if there is none.

**Example**
```
["abc","car","ada","racecar","cool"] → "ada"
["notapalindrome","racecar"]         → "racecar"
["def","ghi"]                        → ""
```

**Constraints**
* `1 <= words.length <= 100`, `1 <= words[i].length <= 100`

## Approach: Compare with the reversed word

> Turn each word around and test whether it is the same.

**Library functions.** This is short, but always reverses the whole word, even if the first and the last letter are different already.

* Time: **O(L)** — for `L` letters in all words.
* Space: **O(w)** — a copy of the longest word with `w` letters.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p2108/v1/FirstPalindrome.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p2108/v1/FirstPalindromeTest.java` | JUnit 6 tests |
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

* [v2-two-pointer-check-per-word](../v2-two-pointer-check-per-word/README.md): Two-pointer check per word (`O(total length)` time, `O(1)` space)
