# 706. Design HashMap — v1: Array with all keys

**Difficulty:** Easy &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/design-hashmap/)

## Problem

Design a hash map **without** any built-in hash table library:
* `put(key, value)`: insert or update;
* `get(key)`: the value, or `-1` if the key is absent;
* `remove(key)`.

**Example**
```
put(1,1); put(2,2); get(1) → 1; get(3) → -1; put(2,1); get(2) → 1; remove(2); get(2) → -1
```

**Constraints**
* `0 <= key, value <= 10^6`; at most `10^4` calls.

## Approach: Array with all keys

> The key is the index, and -1 means that it is absent.

**Direct addressing.** Keys go up to 10⁶, so one array with a place for each possible key is enough. There are no collisions and no hash function, but the array has its full size even for a single entry.

* Time: **O(1)** — for every method.
* Space: **O(R)** — `R` is the number of possible keys.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0706/v1/DesignHashMap.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0706/v1/DesignHashMapTest.java` | JUnit 6 tests |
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

* [v2-separate-chaining-with-resizing](../v2-separate-chaining-with-resizing/README.md): Separate chaining with resizing (`O(1)` time, `O(n)` space)
