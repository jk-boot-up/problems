package com.jk.explore.problems.leetcode.p1901.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class PeakInGridTest {

    private final PeakInGrid solution = new PeakInGrid();

    private void check(int[]... m) {
        int[] p = solution.findPeakGrid(m);
        int r = p[0], c = p[1], x = m[r][c];
        assertTrue(r == 0 || m[r - 1][c] < x);
        assertTrue(c == 0 || m[r][c - 1] < x);
        assertTrue(r == m.length - 1 || m[r + 1][c] < x);
        assertTrue(c == m[0].length - 1 || m[r][c + 1] < x);
    }

    @Test
    void examples() {
        check(new int[]{1, 4}, new int[]{3, 2});
        check(new int[]{10, 20, 15}, new int[]{21, 30, 14}, new int[]{7, 16, 32});
        check(new int[]{5});
        check(new int[]{1, 2, 3, 4, 5}, new int[]{2, 3, 4, 5, 6});
        check(new int[]{9, 1, 2, 3}, new int[]{8, 7, 6, 4}, new int[]{1, 2, 5, 3});
    }
}
