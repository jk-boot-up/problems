package com.jk.explore.problems.leetcode.p2858.v1;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinEdgeReversalsTest {

    private final MinEdgeReversals solution = new MinEdgeReversals();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, 1, 0, 2}, solution.minEdgeReversals(4, new int[][]{{2, 0}, {2, 1}, {1, 3}}));
        assertArrayEquals(new int[]{2, 0, 1}, solution.minEdgeReversals(3, new int[][]{{1, 2}, {2, 0}}));
        assertArrayEquals(new int[]{0, 1}, solution.minEdgeReversals(2, new int[][]{{0, 1}}));
    }
}
