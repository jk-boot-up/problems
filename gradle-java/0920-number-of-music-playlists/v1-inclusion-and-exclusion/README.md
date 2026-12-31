# 920. Number of Music Playlists — v1: Inclusion and exclusion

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

## Approach: Inclusion and exclusion

> Count lists that may leave out songs, then correct with alternating signs.

**Leave out songs.** With only `m` songs available and repeats after `k` others, there are `m! / (m - k)! · (m - k)^(goal - k)` lists, which need not use all songs. Alternating sums over the number of left-out songs remove those that miss some: `Σ (-1)^(n - m) · C(n, m) · lists(m)`. All factorials cancel nicely with modular inverses.

* Time: **O(n log goal)** — one fast power per term.
* Space: **O(n)** — factorials.

## Project layout

| Path | Contents |
|------|----------|
| `src/main/java/com/jk/explore/problems/leetcode/p0920/v1/MusicPlaylists.java` | Solution |
| `src/test/java/com/jk/explore/problems/leetcode/p0920/v1/MusicPlaylistsTest.java` | JUnit 6 tests |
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

* [v2-dp-over-length-and-different-songs](../v2-dp-over-length-and-different-songs/README.md): DP over length and different songs (`O(goal · n)` time, `O(n)` space)
