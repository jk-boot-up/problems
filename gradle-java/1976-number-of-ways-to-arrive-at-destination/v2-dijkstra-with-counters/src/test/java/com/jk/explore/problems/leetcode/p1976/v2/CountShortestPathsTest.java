package com.jk.explore.problems.leetcode.p1976.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class CountShortestPathsTest {

    private final CountShortestPaths solution = new CountShortestPaths();

    @Test
    void examples() {
        assertEquals(4, solution.countPaths(7, new int[][]{{0, 6, 7}, {0, 1, 2}, {1, 2, 3}, {1, 3, 3}, {6, 3, 3}, {3, 5, 1}, {6, 5, 1}, {2, 5, 1}, {0, 4, 5}, {4, 6, 2}}));
        assertEquals(1, solution.countPaths(2, new int[][]{{1, 0, 10}}));
        assertEquals(1, solution.countPaths(1, new int[][]{}));
        assertEquals(2, solution.countPaths(4, new int[][]{{0, 1, 1000000000}, {0, 2, 1000000000}, {1, 3, 1000000000}, {2, 3, 1000000000}}));
    }
}
