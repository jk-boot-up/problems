package com.jk.explore.problems.leetcode.p0851.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class LoudAndRichTest {

    private final LoudAndRich solution = new LoudAndRich();

    @Test
    void examples() {
        assertArrayEquals(new int[]{5, 5, 2, 5, 4, 5, 6, 7}, solution.loudAndRich(new int[][]{{1, 0}, {2, 1}, {3, 1}, {3, 7}, {4, 3}, {5, 3}, {6, 3}}, new int[]{3, 2, 5, 4, 6, 1, 7, 0}));
        assertArrayEquals(new int[]{0}, solution.loudAndRich(new int[][]{}, new int[]{0}));
        assertArrayEquals(new int[]{0, 0, 0}, solution.loudAndRich(new int[][]{{0, 1}, {1, 2}}, new int[]{0, 1, 2}));
    }
}
