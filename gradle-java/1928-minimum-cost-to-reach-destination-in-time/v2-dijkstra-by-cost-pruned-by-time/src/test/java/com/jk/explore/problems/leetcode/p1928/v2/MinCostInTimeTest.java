package com.jk.explore.problems.leetcode.p1928.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinCostInTimeTest {

    private final MinCostInTime solution = new MinCostInTime();

    @Test
    void examples() {
        assertEquals(11, solution.minCost(30, new int[][]{{0, 1, 10}, {1, 2, 10}, {2, 5, 10}, {0, 3, 1}, {3, 4, 10}, {4, 5, 15}}, new int[]{5, 1, 2, 20, 20, 3}));
        assertEquals(48, solution.minCost(29, new int[][]{{0, 1, 10}, {1, 2, 10}, {2, 5, 10}, {0, 3, 1}, {3, 4, 10}, {4, 5, 15}}, new int[]{5, 1, 2, 20, 20, 3}));
        assertEquals(-1, solution.minCost(25, new int[][]{{0, 1, 10}, {1, 2, 10}, {2, 5, 10}, {0, 3, 1}, {3, 4, 10}, {4, 5, 15}}, new int[]{5, 1, 2, 20, 20, 3}));
        assertEquals(7, solution.minCost(5, new int[][]{{0, 1, 9}, {1, 0, 5}}, new int[]{3, 4}));
    }
}
