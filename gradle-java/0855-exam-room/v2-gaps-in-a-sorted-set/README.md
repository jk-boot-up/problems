# 855. Exam Room — v2: Gaps in a sorted set

**Difficulty:** Medium &nbsp;|&nbsp; **Topic:** Design &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/exam-room/)

## Problem

A room has seats `0` to `n - 1` in a row. `seat()` puts a student on the seat with the largest distance to the closest person (lowest number on ties; seat 0 if the room is empty) and returns it. `leave(p)` frees seat `p`.

**Example**
```
n = 10: seat() → 0, seat() → 9, seat() → 4, seat() → 2, leave(4), seat() → 5
```

**Constraints**
* `1 <= n <= 10^9`, up to `10^4` calls

## Approach: Gaps in a sorted set

> Keep all free gaps ordered by the distance they offer, so that the best seat is always the first entry.

**Order the gaps.** A gap `(a, b)` lies between two students, with -1 and `n` as imaginary borders. Its best distance is `(b - a) / 2`, or the full width at a border. A `TreeSet` sorts gaps by distance, then by position. `seat` splits the first gap; `leave` joins the two gaps around the seat, which are found through a sorted set of students.

* Time: **O(log s)** — per call, `s` students in the room.
* Space: **O(s)** — students and gaps.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0855/v2/ExamRoom.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0855/v2/ExamRoomTest.java` | JUnit 6 tests |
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

* [v1-scan-the-sorted-students](../v1-scan-the-sorted-students/README.md): Scan the sorted students (`O(s)` time, `O(s)` space)
