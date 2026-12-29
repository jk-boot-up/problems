package com.jk.explore.problems.leetcode.p2503.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class GridQueriesTest {

    private final GridQueries solution = new GridQueries();

    @Test
    void examples() {
        assertArrayEquals(new int[]{5, 8, 1}, solution.maxPoints(new int[][]{{1, 2, 3}, {2, 5, 7}, {3, 5, 1}}, new int[]{5, 6, 2}));
        assertArrayEquals(new int[]{0}, solution.maxPoints(new int[][]{{5, 2, 1}, {1, 1, 2}}, new int[]{3}));
        assertArrayEquals(new int[]{4, 4, 1}, solution.maxPoints(new int[][]{{1, 2}, {3, 4}}, new int[]{9, 5, 2}));
    }
}
