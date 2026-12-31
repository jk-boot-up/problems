# 20. Valid Parentheses — v1: Remove inner pairs

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/valid-parentheses/)

## Problem

Given a string `s` of the characters `()[]{}`, decide whether it is **valid**: every opening bracket is closed by the same type of
bracket, in the correct order, and every closing bracket has a matching opener.

**Example 1**
```
Input:  s = "()[]{}"
Output: true
```

**Example 2**
```
Input:  s = "(]"
Output: false
```

**Example 3**
```
Input:  s = "([])"
Output: true
```

**Constraints**
* `1 <= s.length <= 10^4`; only `()[]{}`.

## Approach: Remove inner pairs

> Delete (), [] and {} until nothing changes.

**Work from the inside.** A valid string always contains two matching neighbours. Removing them keeps it valid. If the string becomes empty in the end, it was valid.

* Time: **O(n²)** — up to `n / 2` rounds, each over the whole string.
* Space: **O(n)** — the new strings.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0020/v1/ValidParentheses.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0020/v1/ValidParenthesesTest.java` | JUnit 6 tests |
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

* [v2-stack-of-openers](../v2-stack-of-openers/README.md): Stack of openers (`O(n)` time, `O(n)` space)
