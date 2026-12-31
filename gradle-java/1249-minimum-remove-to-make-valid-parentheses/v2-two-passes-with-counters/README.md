# 1249. Minimum Remove to Make Valid Parentheses — v2: Two passes with counters

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Stack &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/minimum-remove-to-make-valid-parentheses/)

## Problem

Remove the minimum number of parentheses from `s` (letters stay) so that the result is valid. Return any valid result.

**Example**
```
"lee(t(c)o)de)" → "lee(t(c)o)de"
"a)b(c)d"       → "ab(c)d"
"))(("          → ""
```

**Constraints**
* `1 <= s.length <= 10^5`

## Approach: Two passes with counters

> Drop unpaired closing brackets from the left, and unpaired opening ones from the right.

**The same pass twice.** Going to the right, a closing bracket without an earlier partner is dropped. Going back to the left, the roles are swapped: an opening bracket without a later partner is dropped. The first pass builds the text in reverse order, the second one turns it around again, so one method is enough.

* Time: **O(n)** — two passes.
* Space: **O(n)** — the text.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p1249/v2/MinRemoveToMakeValid.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p1249/v2/MinRemoveToMakeValidTest.java` | JUnit 6 tests |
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

* [v1-stack-of-open-indices](../v1-stack-of-open-indices/README.md): Stack of open indices (`O(n)` time, `O(n)` space)
