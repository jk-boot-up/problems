package com.jk.explore.problems.leetcode.p0920.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MusicPlaylistsTest {

    private final MusicPlaylists solution = new MusicPlaylists();

    @Test
    void examples() {
        assertEquals(6, solution.numMusicPlaylists(3, 3, 1));
        assertEquals(6, solution.numMusicPlaylists(2, 3, 0));
        assertEquals(2, solution.numMusicPlaylists(2, 3, 1));
        assertEquals(36, solution.numMusicPlaylists(3, 4, 0));
    }
}
