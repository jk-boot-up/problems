# 412. Fizz Buzz — v2: Append the words

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Math &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/fizz-buzz/)

## Problem

Return a list of `1..n` as strings where multiples of 3 are `"Fizz"`, multiples of 5 `"Buzz"`, multiples of both `"FizzBuzz"`.

**Example**
```
n = 5 → ["1","2","Fizz","4","Buzz"]
```

**Constraints**
* `1 <= n <= 10^4`

## Approach: Append the words

> Build the text from one rule per word instead of testing 15.

**Rules as data.** Divisors and words stand in two arrays. For each number, append the word of every divisor that fits. If the text stays empty, use the number. A new rule such as 7 → `Jazz` needs only one more entry.

* Time: **O(n)** — two tests per number.
* Space: **O(1)** — besides the result.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0412/v2/FizzBuzz.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0412/v2/FizzBuzzTest.java` | JUnit 6 tests |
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

* [v1-direct-checks](../v1-direct-checks/README.md): Direct checks (`O(n)` time, `O(1)` space)
