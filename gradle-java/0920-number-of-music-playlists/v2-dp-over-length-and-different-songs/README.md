# 920. Number of Music Playlists — v2: DP over length and different songs

**Difficulty:** Hard &nbsp;|&nbsp; **Topic:** Multidimensional DP &nbsp;|&nbsp; [LeetCode](https://leetcode.com/problems/number-of-music-playlists/)

## Problem

Create a playlist of `goal` songs from `n` different ones so that each song is played at least once, and a song is repeated only after at least `k` other songs. Return the number of playlists modulo `10^9 + 7`.

**Example**
```
n = 3, goal = 3, k = 1 → 6
n = 2, goal = 3, k = 0 → 6
n = 2, goal = 3, k = 1 → 2   ([1,2,1], [2,1,2])
```

**Constraints**
* `0 <= k < n <= goal <= 100`

## Approach: DP over length and different songs

> The next song is either new or one that was not among the last k.

**Last song.** `ways[j]` for the current length counts the lists with `j` different songs. Append a new song: `n - (j - 1)` choices from a list with `j - 1`. Or repeat one: the last `k` songs are forbidden and all different, so `j - k` remain.

* Time: **O(goal · n)** — each length and number of songs.
* Space: **O(n)** — one row.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0920/v2/MusicPlaylists.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0920/v2/MusicPlaylistsTest.java` | JUnit 6 tests |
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

* [v1-inclusion-and-exclusion](../v1-inclusion-and-exclusion/README.md): Inclusion and exclusion (`O(n log goal)` time, `O(n)` space)
