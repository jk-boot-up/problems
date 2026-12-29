package com.jk.explore.problems.leetcode.p1368.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinCostValidPathTest {

    private final MinCostValidPath solution = new MinCostValidPath();

    @Test
    void examples() {
        assertEquals(3, solution.minCost(new int[][]{{1, 1, 1, 1}, {2, 2, 2, 2}, {1, 1, 1, 1}, {2, 2, 2, 2}}));
        assertEquals(0, solution.minCost(new int[][]{{1, 1, 3}, {3, 2, 2}, {1, 1, 4}}));
        assertEquals(1, solution.minCost(new int[][]{{1, 2}, {4, 3}}));
        assertEquals(0, solution.minCost(new int[][]{{4}}));
    }
}
