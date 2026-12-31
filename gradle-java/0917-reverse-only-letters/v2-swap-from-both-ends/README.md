# 917. Reverse Only Letters — v2: Swap from both ends

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Two Pointers &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/reverse-only-letters/)

## Problem

Reverse the letters of `s`; all other characters keep their places.

**Example**
```
"ab-cd"                → "dc-ba"
"a-bC-dEf-ghIj"        → "j-Ih-gfE-dCba"
"Test1ng-Leet=code-Q!" → "Qedo1ct-eeLg=ntse-T!"
```

**Constraints**
* `1 <= s.length <= 100`

## Approach: Swap from both ends

> Both pointers skip everything that is not a letter.

**Two pointers.** If the left character is not a letter, move right; if the right one is not a letter, move left. Otherwise swap both.

* Time: **O(n)** — each position is passed once.
* Space: **O(n)** — the character array.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0917/v2/ReverseOnlyLetters.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0917/v2/ReverseOnlyLettersTest.java` | JUnit 6 tests |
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

* [v1-stack-of-letters](../v1-stack-of-letters/README.md): Stack of letters (`O(n)` time, `O(n)` space)
