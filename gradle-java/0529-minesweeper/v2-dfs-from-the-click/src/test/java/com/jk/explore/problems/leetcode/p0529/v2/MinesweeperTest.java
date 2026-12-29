package com.jk.explore.problems.leetcode.p0529.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinesweeperTest {

    private final Minesweeper solution = new Minesweeper();

    private void check(String expected, int r, int c, String... rows) {
        char[][] b = new char[rows.length][];
        for (int i = 0; i < b.length; i++) b[i] = rows[i].toCharArray();
        StringBuilder got = new StringBuilder();
        for (char[] row : solution.updateBoard(b, new int[]{r, c})) got.append(row).append('/');
        assertEquals(expected, got.toString());
    }

    @Test
    void examples() {
        check("B1E1B/B1M1B/B111B/BBBBB/", 3, 0, "EEEEE", "EEMEE", "EEEEE", "EEEEE");
        check("B1E1B/B1X1B/B111B/BBBBB/", 1, 2, "B1E1B", "B1M1B", "B111B", "BBBBB");
        check("2M/ME/", 0, 0, "EM", "ME");
    }
}
