package com.jk.explore.problems.leetcode.p3108.v2;

import org.junit.jupiter.api.Test;
import org.junit.jupiter.params.ParameterizedTest;
import org.junit.jupiter.params.provider.CsvSource;
import java.util.*;

import static org.junit.jupiter.api.Assertions.*;

class MinimumCostWalkTest {

    private final MinimumCostWalk solution = new MinimumCostWalk();

    @Test
    void examples() {
        assertArrayEquals(new int[]{1, -1}, solution.minimumCost(5, new int[][]{{0, 1, 7}, {1, 3, 7}, {1, 2, 1}}, new int[][]{{0, 3}, {3, 4}}));
        assertArrayEquals(new int[]{0}, solution.minimumCost(3, new int[][]{{0, 2, 7}, {0, 1, 15}, {1, 2, 6}, {1, 2, 1}}, new int[][]{{1, 2}}));
        assertArrayEquals(new int[]{-1}, solution.minimumCost(2, new int[][]{}, new int[][]{{0, 1}}));
        assertArrayEquals(new int[]{6, 4}, solution.minimumCost(4, new int[][]{{0, 1, 6}, {2, 3, 12}, {3, 2, 5}}, new int[][]{{0, 1}, {2, 3}}));
    }
}
